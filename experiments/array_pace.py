"""Cross-buoy pace test. See array-pace-plan.md. Times in samples until scoring."""
import argparse
import hashlib
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from statistics import median

import h5py
import numpy as np
from scipy import ndimage, signal

HZ = 100_000
DEV = "2023-12-15"
CHANNELS = ("Tetra-A", "Tetra-B", "Tetra-C", "Tetra-Top")


def load(root, key, digest):
    stem, buoy, start, duration = key.split("_")
    start = int(start)*HZ
    cache = root/(key+".npy")
    if cache.exists():
        x = np.load(cache, allow_pickle=False)
    else:
        with h5py.File(root/(stem+".hdf5"), "r") as f:
            group = f[f"recorders/Rec-{buoy}/channels"]
            x = [group[c][start:start+int(duration)*HZ] for c in CHANNELS]
    x = np.asarray(x, dtype="<f4")
    if x.shape != (4, 60*HZ) or hashlib.sha256(x.tobytes()).hexdigest() != digest:
        raise ValueError(f"Check input samples for {key}")
    return x


@dataclass
class Pulse:
    t: int
    direction: np.ndarray
    path: int


def distance(p, q):
    return np.linalg.norm(p.direction-q.direction)


def pulses(samples, counts, reset):
    sos = signal.butter(4, (3000, 20000), "bandpass", fs=HZ, output="sos")
    x = signal.sosfilt(sos, samples)
    rms = np.sqrt(np.maximum(ndimage.uniform_filter1d(x[0]**2, 30), 0))
    # Causal noise estimate, with the centred RMS window fully in the past.
    floor = [np.median(rms[k-50000:k]) for k in range(50000, len(rms), 5000)]
    peaks = np.flatnonzero(rms == ndimage.maximum_filter1d(rms, 1001))
    out, latest = [], {}
    for i in peaks:
        if i < 50020 or i >= len(rms)-1000 or rms[i] < 3.5*floor[(i-50020)//5000]:
            continue
        counts["peaks"] += 1
        ref = x[0, i-120:i+120]
        delays = [0]
        for ch in x[1:]:
            w = ch[i-152:i+152]
            cc = np.correlate(w, ref)
            k = cc.argmax()
            if cc[k] < .60*np.linalg.norm(ref)*np.linalg.norm(w[k:k+240]):
                break
            delays.append(k-32)
        if len(delays) != 4:
            continue
        v = delays-np.mean(delays)
        if not 16 <= np.linalg.norm(v) <= 22:
            continue
        counts["coherent"] += 1
        p = Pulse(int(i), v, len(out))
        latest = {k: q for k, q in latest.items() if i-q.t <= 150000}
        near = [q for q in latest.values() if distance(p, q) <= 4]
        if any(i-q.t <= 4000 for q in near):
            counts["merged"] += 1
            continue
        if len(near) == 1:
            p.path = near[0].path
        else:
            counts["ambiguous" if near else "new"] += 1
            if reset:
                for q in near:
                    del latest[q.path]
        latest[p.path] = p
        out.append(p)
    counts["pulses"] += len(out)
    return out


def regular(seq):
    gaps = [b.t-a.t for a, b in zip(seq, seq[1:])]
    m = median(gaps)
    return m if min(gaps) >= 35000 and max(gaps) <= 130000 and all(
        abs(g-m) <= .2*m for g in gaps) else None


def witness(history, other, require_last=False):
    """Match by one common offset on one witness path, tolerating missing pulses."""
    matches = defaultdict(list)
    for p in history:
        for q in other:
            if abs(q.t-p.t) <= 85000:
                matches[q.path].append((q.t-p.t, p.t, q))
    options = []
    for group in matches.values():
        group.sort(key=lambda m: m[0])
        for i, (start, _, _) in enumerate(group):
            aligned = [row for row in group[i:] if row[0]-start <= 800]
            n = len(aligned)
            if n < 3 or len({t for _, t, _ in aligned}) < n:
                continue
            if require_last and not any(t == history[-1].t for _, t, _ in aligned):
                continue
            offset = round((start+aligned[-1][0])/2)
            options.append((n, offset, max((q for _, _, q in aligned), key=lambda q: q.t)))
    if not options:
        return None
    n, offset, end = max(options, key=lambda a: a[0])
    if any(q.path != end.path or abs(d-offset) > 800 for _, d, q in options):
        return None
    return n, offset, end


def copies(a, b):
    offsets = sorted(x.t-y.t for x in a for y in b)
    return any(offsets[i+2]-d <= 500 for i, d in enumerate(offsets[:-2]))


def choose(b, paths, other, counts):
    match_b = witness(b, other)
    if not match_b:
        counts["B unconfirmed"] += 1
        return
    candidates = []
    for seq in paths.values():
        if len(seq) < 5 or distance(seq[-1], b[-1]) < 10:
            continue
        a = seq[-5:]
        m = regular(a[:4])
        gap = a[-1].t-a[-2].t
        if not m or not 35000 <= gap <= 130000 or not 1000 <= b[-1].t-a[-1].t < m:
            continue
        match_a = witness(a, other, True)
        if not match_a or match_a[2].path == match_b[2].path or distance(
                match_a[2], match_b[2]) < 10:
            counts["A pairs unconfirmed"] += 1
        elif copies(a, b):
            counts["echo pairs"] += 1
        else:
            candidates.append((match_a[0], a[-1].t, a, match_a, gap/m-1))
    if not candidates:
        counts["no A"] += 1
        return
    _, _, a, ma, change = max(candidates, key=lambda z: z[:2])
    return a, ma, match_b, change


@dataclass
class Trial:
    minute: int
    a: int
    b: int
    when_a: int
    when_b: int
    end: int
    offset_a: int
    offset_b: int
    observed: int
    base: int
    change: float
    own: float
    strict: bool
    witness_end: int


def trials(minute, primary, other, counts, bounds):
    paths, follow = defaultdict(list), defaultdict(list)
    for p in primary:
        follow[p.path].append(p.t)
    for p in primary:
        paths[p.path].append(p)
        if p.t >= 5760000:
            counts["edge"] += 1
            continue
        b = paths[p.path][-4:]
        m = regular(b) if len(b) == 4 else None
        if not m:
            counts["short or irregular"] += 1
            continue
        # Both pulse lists have 10 ms processing allowance. No future match.
        earlier = [q for q in other if p.t-610000 <= q.t <= p.t]
        choice = choose(b, paths, earlier, counts)
        if not choice:
            continue
        a, ma, mb, change = choice
        counts["issued"] += 1
        bounds.append(abs(m*.1*np.clip(change, -.2, .2))/100)
        remaining = follow[p.path][len(paths[p.path]):]
        if not remaining or remaining[0]-p.t > 150000:
            counts["missing"] += 1
            continue
        end = remaining[0]
        confirm = [q for q in other if q.path == mb[2].path
                   and abs(q.t-end-mb[1]) <= 400 and q.t > mb[2].t]
        if len(confirm) != 1:
            counts["unconfirmed return"] += 1
            continue
        if confirm[0].t <= p.t+1000 or end <= p.t+1000:
            counts["already present"] += 1
            continue
        bounds.pop()
        strict = (ma[0] == 5 and mb[0] == 4 and abs(mb[2].t-p.t-mb[1]) <= 400
                  and not any(q.path == mb[2].path and mb[2].t < q.t < confirm[0].t
                              for q in other))
        counts["scored"] += 1
        yield Trial(minute, a[-1].path, p.path, a[-1].t, p.t, end, ma[2].t-a[-1].t,
                    mb[1], end-p.t, m, change, (p.t-b[-2].t)/m-1, strict, confirm[0].t)


def report(day, rows, details, rng, bounds):
    if details:
        for r in rows:
            print("trial", day, *vars(r).values())
    if not rows:
        print(day, "no scored returns")
        return
    actual, base, change, own = np.array([
        [r.observed, r.base, r.change, r.own] for r in rows]).T
    def error(update):
        return np.abs(actual-base*(1+.1*np.clip(update, -.2, .2)))/100
    scores = np.array([error(k) for k in (0, change, -change, own)])
    gain = scores[0]-scores[1]
    strict = [r.strict for r in rows]
    print(day, "strict", sum(strict), "gain", gain[strict].mean() if any(strict) else "none",
          "bounds", (gain.sum()+np.array([-1, 1])*sum(bounds))/(len(rows)+len(bounds)))
    distinct = np.array([abs(r.offset_a-r.offset_b) > 500 for r in rows])
    print(day, "distinct delays", distinct.sum(), "strict too", sum(distinct & strict),
          "gain", gain[distinct].mean() if any(distinct) else "none")
    drops = []
    for minute, path in {(r.minute, p) for r in rows for p in (r.a, r.b)}:
        keep = [r.minute != minute or path not in (r.a, r.b) for r in rows]
        if any(keep):
            drops.append(gain[keep].mean())
    print(day, len(rows), "MAE ms baseline/update/opposite/own", scores.mean(1),
          "gain", gain.mean(), "wins", sum(gain > 0), "losses", sum(gain < 0),
          "drop path", (min(drops), max(drops)) if drops else "none")
    null = [np.mean(scores[0]-error(np.roll(change, rng.integers(len(rows)))))
            for _ in range(999)]
    return scores.mean(1), np.array(null)


def run(root, dev, details, reset):
    manifest = Path(__file__).with_name("array-pace.sha256")
    inputs = {key: sha for sha, key in (s.split() for s in manifest.read_text().splitlines())}
    groups = defaultdict(list)
    results = []
    bounds = defaultdict(list)
    for key in sorted(inputs, key=lambda k: (k.split("_")[0], int(k.split("_")[2]))):
        stem, buoy, start, _ = key.split("_")
        day = stem[:10]
        if buoy != "B" or (day == DEV) != dev:
            continue
        witness_id = "A" if day == "2023-12-01" else "D"
        second = key.replace("_B_", f"_{witness_id}_")
        cb, cd, counts = Counter(), Counter(), Counter()
        p = pulses(load(root, key, inputs[key]), cb, reset)
        q = pulses(load(root, second, inputs[second]), cd, reset)
        groups[day].extend(trials(int(start), p, q, counts, bounds[day]))
        print(day, start, "B", dict(cb), witness_id, dict(cd), "flow", dict(counts), flush=True)
    rng = np.random.default_rng(23)
    for day, rows in groups.items():
        score = report(day, rows, details, rng, bounds[day])
        if score:
            results.append(score)
    if results:
        errors, null = map(np.array, zip(*results))
        gain = errors[:, 0]-errors[:, 1]
        print("dates", len(results), "mean", errors.mean(0), "gain", gain.mean(),
              "rotation tail", (1+sum(null.mean(0) >= gain.mean()-1e-12))/1000)
        if len(results) > 1:
            print("drop each date", (gain.sum()-gain)/(len(gain)-1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--transfer", action="store_true")
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--reset", action="store_true", help="post hoc path reset")
    args = parser.parse_args()
    run(args.root, not args.transfer, args.details, args.reset)
