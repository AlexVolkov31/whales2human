"""S08. Can two projected clicks predict a timing adjustment? See pacific-arrival-plan.md."""
import argparse
import hashlib
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from statistics import median

import numpy as np
import soundfile as sf
from scipy import ndimage, signal

DEV = "20170716"
TRANSFER = ("20170918", "20171201")
CONTROL = ("20170811", "20170917")
EXTRA = ("20170819", "20170904", "20171025", "20171107")
# Separation of sensors 1 and 5, and of 4 and 6, from the S08 survey.
DIST = {DEV: (39.26, 1.96), "20170918": (43.82, 1.96), "20171201": (30.11, 1.95),
        "20170811": (39.50, 1.96), "20170917": (43.82, 1.96),
        "20170819": (39.50, 1.96), "20170904": (24.59, 2.02),
        "20171025": (30.11, 1.95), "20171107": (30.11, 1.95)}
# Reversed 6-to-2 span, opposing 3 and 1 spacing and local 6-to-5/4 distances.
REVERSE = {DEV: (39.28, 1.98, 1., 1.96), "20170918": (43.84, 1.98, 1., 1.96),
           "20171201": (30.12, 1.98, .99, 1.95), "20170811": (39.52, 1.98, 1., 1.96),
           "20170917": (43.84, 1.98, 1., 1.96)}
MS = 100  # analysis samples per millisecond


def filtered(path, digest):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
            raise ValueError(f"Check release of {path.name}")
    sos = signal.butter(4, (3000, 20000), "bandpass", fs=500000, output="sos")
    out = np.empty((6, 6000000))
    state = np.zeros((len(sos), 6, 2))
    with sf.SoundFile(path) as f:
        if (f.channels, f.samplerate, f.frames) != (6, 500000, 30000000):
            raise ValueError(path.name)
        for i, block in enumerate(f.blocks(blocksize=500000, dtype="float32")):
            x, state = signal.sosfilt(sos, block.T, zi=state)
            out[:, i*100000:(i+1)*100000] = x[:, ::5]
    return out


def match(ref, y, lo, hi):
    block = y[lo-45:hi+45]
    dot = np.correlate(block, ref)
    energy = np.r_[0., np.cumsum(block**2)]
    cc = dot/np.sqrt((ref@ref)*np.maximum(energy[90:]-energy[:-90], 1e-14))
    i = int(np.argmax(abs(cc)))
    return lo+i, abs(cc[i])


@dataclass
class Pulse:
    t: int
    lag: int
    path: int
    retired: tuple


def detect(x, day, count, reverse):
    if reverse:
        x = x[::-1]
        span, short, near, far = REVERSE[day]
    else:
        span, short = DIST[day]
        near, far = .98, 1.98
    limit = int(span/1400*100000)
    rms = np.sqrt(np.maximum(ndimage.uniform_filter1d(x[4]**2, 28), 0))
    floor = [np.median(rms[i:i+50000]) for i in range(0, len(rms)-50000, 5000)]
    peaks = np.flatnonzero(rms == ndimage.maximum_filter1d(rms, 801))
    active, pulses = {}, []
    for t in map(int, peaks):
        if (not 50020 <= t < len(rms)-2500 or rms[t] == 0
                or rms[t] < 2.8*floor[(t-50020)//5000]):
            continue
        count["peaks"] += 1
        ref = x[4, t-45:t+45]
        u, r4 = match(ref, x[3], t-73, t+73)
        v, r6 = match(ref, x[5], t-73, t+73)
        if min(r4, r6) < .70 or abs(v+u-2*t) > 4:
            count["end triplet"] += 1
            continue
        expected = round(t-(v-u)*span/short)
        lo, hi = max(t-limit, expected-420), min(t+limit, t+2200, expected+420)
        if lo > hi:
            count["search limit"] += 1
            continue
        a, r1 = match(ref, x[0], lo, hi)
        slope = (v-u)/short
        b, c = a+round(near*slope), a+round(far*slope)
        _, r2 = match(ref, x[1], b-10, b+10)
        _, r3 = match(ref, x[2], c-15, c+15)
        if r1 < .60 or max(r2, r3) < .60:
            count["first triplet"] += 1
            continue
        count["all six support"] += int(min(r2, r3) >= .60)
        lag = a-t
        active = {k: p for k, p in active.items() if t-p.t <= 200000}
        close = [k for k, p in active.items() if abs(p.lag-lag) <= 15]
        if any(t-active[k].t <= 4000 for k in close):
            count["merged"] += 1
            continue
        if len(close) == 1:
            key = close[0]
        else:
            count["ambiguous" if close else "new"] += 1
            for k in close:
                del active[k]
            key = len(pulses)
        active[key] = Pulse(t, lag, key, tuple(close) if len(close) > 1 else ())
        pulses.append(active[key])
    count["retained"] += len(pulses)
    return pulses


def period(seq):
    if len(seq) < 4:
        return None
    gaps = [b.t-a.t for a, b in zip(seq[-4:], seq[-3:])]
    m = median(gaps)
    if min(gaps) >= 35000 and max(gaps) <= 150000 and all(abs(g-m) <= .15*m for g in gaps):
        return m


def choose(paths, b):
    options = []
    for a in paths.values():
        age = b[-1].t-a[-1].t
        if not 0 < age <= 150000:
            continue
        m = period(a)
        if not m or age > m:
            continue
        if min(abs(p.lag-q.lag) for p in a[-4:] for q in b[-4:]) < 120:
            continue
        delta = sorted(p.t-q.t for p in a[-4:] for q in b[-4:])
        if any(v-u <= 500 for u, v in zip(delta, delta[2:])):
            continue
        length = 3
        for j in range(len(a)-4, 0, -1):
            gap = a[j].t-a[j-1].t
            if not 35000 <= gap <= 150000 or abs(gap-m) > .15*m:
                break
            length += 1
        options.append((length, -age, a, m))
    if options:
        return max(options, key=lambda x: x[:2])[2:]


@dataclass
class Forecast:
    file: str
    condition: str
    a: int
    b: int
    a_time: int
    b_time: int
    gap: int
    phase: int
    last: int
    actual: int | None
    masked: bool
    alternate: tuple | None


def trials(file, pulses, count):
    paths, all_paths = defaultdict(list), defaultdict(list)
    for p in pulses:
        all_paths[p.path].append(p)
    for p in pulses:
        for old in p.retired:
            paths.pop(old, None)
        b = paths[p.path]
        b.append(p)
        if p.t >= 5790000:
            count["edge"] += 1
            continue
        m = period(b)
        if not m:
            count["irregular or short"] += 1
            continue
        pair = choose(paths, b)
        if not pair:
            count["no A"] += 1
            continue
        count["opportunities"] += 1
        a, am = pair
        phase = p.t+m-a[-1].t-am
        if 1000 <= abs(phase) <= 10000:
            label = "near"
        elif 20000 <= abs(phase) <= 40000:
            label = "far"
        else:
            count["other phase"] += 1
            continue
        count[label] += 1
        actual, masked, alternate = None, False, None
        seq = all_paths[p.path]
        if len(seq) > len(b) and 2500 < seq[len(b)].t-p.t <= 200000:
            q = seq[len(b)]
            actual = q.t-p.t
            masked = any(abs(q.t-u.t) <= 2500 for u in all_paths[a[-1].path])
            alternate = (p.t+p.lag+m-(a[-1].t+a[-1].lag+am), q.t+q.lag-p.t-p.lag)
            count[label+" scored"] += 1
        else:
            count[label+" missing"] += 1
        yield Forecast(file, label, a[-1].path, p.path, a[-1].t, p.t, m, phase,
                       p.t-b[-2].t, actual, masked, alternate)


def summarize(rows, rng):
    verified = [r for r in rows if r.actual is not None]
    if not verified:
        print("no verified returns")
        return
    def loss(vector):
        return np.abs(vector)/MS

    residual = np.array([r.actual-r.gap for r in verified])
    step = np.sign([r.phase for r in verified])*1000
    scores = np.array([loss(v) for v in (residual, residual-step, residual+step,
                       np.array([r.actual-r.last for r in verified]))])
    gain = scores[0]-scores[1]
    missing = len(rows)-len(verified)
    bounds = (gain.sum()+10*missing*np.array([-1, 1]))/len(rows)
    print("verified", len(gain), "/", len(rows), "MAE median/away/toward/last",
          scores.mean(1), "gain", gain.mean(), "wins", sum(gain > 0),
          "losses", sum(gain < 0), "move later", sum(step > 0), "bounds", bounds)
    keep = [not r.masked for r in verified]
    shift, alt = np.array([r.alternate for r in verified]).T
    alt -= np.array([r.gap for r in verified])
    print("mask guard", sum(keep), gain[keep].mean() if any(keep) else "none",
          "channel 1 gain", (loss(alt)-loss(alt-np.sign(shift)*1000)).mean())
    sizes = Counter((r.file, p) for r in verified for p in (r.a, r.b))
    deleted = []
    for (f, p), n in sizes.items():
        subset = [r.file != f or p not in (r.a, r.b) for r in verified]
        if any(subset):
            deleted.append((n, gain[subset].mean()))
    if deleted:
        print("path deletion", np.min(deleted, axis=0)[1], np.max(deleted, axis=0)[1],
              "largest", max(sizes.values()),
              [round(float(v), 4) for n, v in deleted if n == max(sizes.values())])
    null = [np.mean(scores[0]-loss(residual-np.roll(step, j)))
            for j in rng.integers(len(step), size=999)]
    return gain.mean(), np.array(null)


def run(root, days, details, reverse):
    manifest = Path(__file__).with_name("pacific-arrival.sha256")
    by_day, files = defaultdict(list), Counter()
    for line in manifest.read_text().splitlines():
        digest, name = line.split()
        day = name.split("_")[1]
        if day not in days:
            continue
        count = Counter()
        p = detect(filtered(root/name, digest), day, count, reverse)
        by_day[day].extend(trials(name, p, count))
        files[day] += 1
        print(name, dict(count), flush=True)
    if set(by_day) != set(days):
        raise ValueError("Check input manifest")
    rng = np.random.default_rng(43)
    scored = []
    for day in sorted(by_day):
        print(day, files[day], "files")
        if details:
            for r in by_day[day]:
                print("trial", *vars(r).values())
        for label in ("near", "far"):
            group = [r for r in by_day[day] if r.condition == label]
            print(day, label, len(group))
            result = summarize(group, rng)
            if result and day not in CONTROL and label == "near":
                scored.append(result)
    if scored:
        gains, nulls = zip(*scored)
        avg = np.mean(gains)
        print("near dates", len(scored), "gain", avg,
              "rotation tail", (1+sum(np.mean(nulls, axis=0) >= avg-1e-12))/1000)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    split = parser.add_mutually_exclusive_group()
    split.add_argument("--transfer", action="store_true")
    split.add_argument("--extra", action="store_true")
    parser.add_argument("--reverse", action="store_true")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    if args.extra and args.reverse:
        parser.error("The additional dates use the original detector only.")
    dates = EXTRA if args.extra else TRANSFER+CONTROL if args.transfer else (DEV,)
    if args.reverse:
        print("reversed sensor indices: 5 means original 2 and 1 means original 6")
    run(args.root, dates, args.details, args.reverse)
