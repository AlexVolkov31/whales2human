"""T02 #62. Forecast a second mark by 180 ms at the time of the first."""
import argparse
import csv
import hashlib
from bisect import bisect_left
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import accumulate, pairwise
from pathlib import Path

import numpy as np
from scipy.special import expit
import xlrd

SEC = 10**9
EPS = 2_000_000
FAST = 180_000_000
DEV = "106a 114b 119b 061b 078a 085a 090a".split()
TEST = ["103a", "140", "143"]
REMOTE = ["CETI22", "CETI23"]
BIRTH = "birth"
FILES = {}
for filename in ("inputs.sha256", "paired-opening.sha256"):
    for line in Path(__file__).with_name(filename).read_text().splitlines():
        digest, name = line.split()
        FILES[name] = digest


def checked(root, name):
    path = root/name
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != FILES[name]:
            raise ValueError(f"Check release of {name}")
    return path


def ns(t):
    return round(float(t)*SEC)


@dataclass
class Call:
    row: int
    role: int
    times: list
    disputed: bool = False

    @property
    def t(self):
        return self.times[0]

    @property
    def gap(self):
        return self.times[1]-self.t if len(self.times) > 1 else 0


def recordings(root, anonymous):
    recs, credits = defaultdict(list), defaultdict(list)

    def store(day, tag, rec, call, use=True):
        if call.role == 1 and len(call.times) >= 4:
            credits[day[:3], len(call.times)].append((tag, call))
        if use:
            recs[day, rec].append(call)

    for name in sorted(FILES):
        if name.startswith(("S04/", "Remote/")) and name.endswith(".xls"):
            may = name.startswith("S04/")
            if not (may or anonymous):
                continue
            rec = Path(name).stem
            sheet = xlrd.open_workbook(str(checked(root, name))).sheet_by_index(0)
            use = not may or (set(sheet.col_values(1)[1:]) <= {0, 1}
                              and rec != "sw140b_Coda_27")
            if not use:
                print("excluded", rec, sheet.nrows-1)
            for i in range(int(may), sheet.nrows):
                row = sheet.row_values(i)
                times = [ns(t) for t in row[4 if may else 0:] if t != ""]
                role = int(row[1] == 1) if may else -1
                store(rec[2:5] if may else rec[:6], rec[:6], rec, Call(i+1, role, times), use)
        elif name.endswith(("dialogues.csv", "2025.csv", "Haifa_annotations.csv")):
            birth = name.startswith("S05/")
            if birth and not anonymous:
                continue
            with checked(root, name).open(newline="") as f:
                for i, r in enumerate(csv.DictReader(f), 2):
                    if birth:
                        gaps = [ns(r[f"ICI{k}"]) for k in range(1, 40)]
                        while gaps and gaps[-1] == 0:
                            gaps.pop()
                        times = list(accumulate(gaps, initial=ns(r["TfS"])))
                        store(BIRTH, "", r["Recording"], Call(i, -1, times))
                        continue
                    rec = r["REC"]
                    tag = rec[2:6]
                    if name.startswith("S01/"):
                        if tag[:3] not in {d[:3] for d in DEV}:
                            continue
                    elif tag != "103a":
                        continue
                    gaps = [ns(r[f"ICI{k}"]) for k in range(1, int(float(r["nClicks"])))]
                    times = list(accumulate(gaps, initial=ns(r["TsTo"])))
                    store(tag, tag, rec, Call(i, int(r["Whale"] == "1"), times), tag in DEV+TEST)
    for group in credits.values():
        for tag, c in group:
            for tag2, other in group:
                if tag == tag2:
                    continue
                if all(abs((b-a)-(v-u)) <= EPS
                       for (a, b), (u, v) in zip(pairwise(c.times), pairwise(other.times))):
                    c.disputed = True
                    break
    return recs


@dataclass
class Pair:
    day: str
    rec: str
    a: Call
    b: Call
    continuous: list
    indicators: list
    repeat: float


def select(recs, anonymous):
    counts, result = defaultdict(Counter), []
    for (day, rec), calls in sorted(recs.items()):
        n = counts[day]
        calls.sort(key=lambda c: (c.t, c.row))
        marks = sorted((t, c.row) for c in calls for t in c.times)
        n.update(files=1, series=len(calls), clicks=len(marks))

        def clash(call, t, until):
            i = bisect_left(marks, (t-EPS, 0))
            while i < len(marks) and marks[i][0] <= min(t+EPS, until):
                if marks[i][1] != call.row:
                    return True
                i += 1
            return False

        for i, b in enumerate(calls):
            if not anonymous and b.role != 1:
                continue
            n["anchors"] += 1
            if i == 0:
                n["first"] += 1
                continue
            a = calls[i-1]
            lag = b.t-a.t
            if not FAST <= lag <= 1.5*SEC:
                n["lag"] += 1
                continue
            if not anonymous and (a.role != 0 or b.disputed):
                n["role"] += 1
                continue
            if clash(a, a.t, b.t) or clash(b, b.t, b.t) or (
                    0 < a.gap <= FAST and clash(a, a.times[1], b.t)):
                n["conflict"] += 1
                continue
            if min(a.gap, b.gap) <= 0:
                n["unknown"] += 1
                continue
            if any(clash(c, t, t+EPS) for c in (a, b) for t in c.times[:2]):
                n["validation"] += 1
                continue
            # Exclude A and B. No earlier opening seen past the time A started.
            prior = [p for p in calls[:i-1] if 0 < a.t-p.t <= 16*SEC]
            numeric, indicators, known = [lag/SEC], [], []
            repeat = .5
            for role in ([None] if anonymous else [1, 0]):
                hist = [p for p in reversed(prior) if role is None or p.role == role]
                numeric.extend((sum(a.t-p.t <= 10*SEC for p in hist),
                                (a.t-hist[0].t)/SEC if hist else 16))
                labels = []
                for p in hist:
                    if (p.gap > 0 and a.t-p.t >= FAST and p.times[1] <= a.t
                            and not (p.disputed and not anonymous)
                            and not any(clash(p, t, a.t) for t in p.times[:2])):
                        labels.append(int(p.gap <= FAST))
                    else:
                        labels.append(None)
                valid = [k for k in labels if k is not None]
                if role == 1 and valid:
                    repeat = .25+.5*valid[0]
                known.extend(valid)
                for k in (labels+[None, None])[:2]:
                    indicators.extend((k == 1, k is None))
            numeric.append((1+sum(known))/(2+len(known)))
            result.append(Pair(day, rec, a, b, numeric, indicators, repeat))
            n["scored"] += 1
    for d, c in sorted(counts.items()):
        print(d, dict(c))
    return result


def fit(x, y, train, test):
    z = x[train]
    b = np.zeros(x.shape[1])
    reg = 5*np.eye(len(b))
    reg[0, 0] = 0
    if len(set(y[train])) != 2:
        raise ValueError("Training needs both classes")
    for _ in range(50):
        p = expit(z@b)
        g = z.T@(p-y[train])+reg@b
        h = (z.T*(p*(1-p)))@z+reg
        step = np.linalg.solve(h, g)
        b -= step
        if abs(step).max() < 1e-10:
            return expit(x[test]@b), b[-1]
    raise ValueError("Logistic fit failed")


def evaluate(pairs, anonymous=False, details=False, omit=None):
    days = np.array([p.day for p in pairs])
    cue = np.array([p.a.gap <= FAST for p in pairs], float)
    y = np.array([p.b.gap <= FAST for p in pairs], float)
    history = np.array([p.continuous for p in pairs])
    indicators = np.array([p.indicators for p in pairs])
    groups = defaultdict(list)
    for i, p in enumerate(pairs):
        groups[p.rec].append(i)
    dev = [d for d in DEV if d != omit]
    train_pool = np.isin(days, dev)
    folds = []
    baseline = np.zeros(len(y))
    repeat = np.array([p.repeat for p in pairs])
    for day in ([] if anonymous else dev)+[None]:
        test = ~train_pool if day is None else days == day
        train = train_pool & ~test
        raw = history[train]
        scale = raw.std(0)
        x = np.column_stack((np.ones(len(y)),
                            (history-raw.mean(0))/np.where(scale > 0, scale, 1),
                            indicators))
        baseline[test], _ = fit(x, y, train, test)
        folds.append((x, train, test))

    def predict(c):
        out = np.zeros(len(y))
        for x, train, test in folds:
            out[test], beta = fit(np.column_stack((x, c)), y, train, test)
        return out, beta

    updated, beta = predict(cue)
    print("full development beta", round(float(beta), 6))
    cost = (np.column_stack((baseline, updated, repeat))-y[:, None])**2
    gain = cost[:, 0]-cost[:, 1]
    if details:
        for i, p in enumerate(pairs):
            if anonymous and train_pool[i]:
                continue
            print("trial", p.day, p.rec, p.a.row, p.b.row, p.a.role, p.b.role,
                  (p.b.t-p.a.t)/SEC, p.a.gap/SEC, p.b.gap/SEC,
                  f"{baseline[i]:.8f} {updated[i]:.8f} {gain[i]:+.8f}")

    def report(name, dates, keep=True):
        means = []
        for d in dates:
            k = (days == d) & keep
            if not any(k):
                print(d, "empty")
                continue
            means.append(cost[k].mean(0))
            sub = [(int(sum(y[k & (cue == v)])), int(sum(k & (cue == v)))) for v in (0, 1)]
            print(d, "quick B / all by late, quick A", sub, "records",
                  len(set(pairs[i].rec for i in np.flatnonzero(k))),
                  "Brier", means[-1][:2 if anonymous else 3],
                  "gain", round(float(gain[k].mean()), 6))
        if means:
            diffs = np.array(means)[:, 0]-np.array(means)[:, 1]
            print(name, "mean", np.mean(means, axis=0)[:2 if anonymous else 3],
                  "saved", round(float(diffs.mean()), 6))
            if len(diffs) > 1:
                print("omit one test day", (diffs.sum()-diffs)/(len(diffs)-1))

    if anonymous:
        same = np.array([p.a.role == p.b.role for p in pairs])
        report("May same", TEST[1:], same)
        report("May different", TEST[1:], ~same)
        for day in REMOTE+[BIRTH]:
            report(day, [day])
        return baseline, updated, beta
    report("development", dev)
    report("transfer", TEST)
    if omit:
        return
    for label, keep in [
        ("remove echoes", [abs(p.a.gap-p.b.gap) > EPS for p in pairs]),
        ("extra lead", [p.b.t-p.a.t >= FAST+100_000_000 for p in pairs]),
    ]:
        report(label+" development", dev, keep)
        report(label+" transfer", TEST, keep)
    weights = np.zeros((2, len(y)))
    for i, ds in enumerate((dev, TEST)):
        used = [d for d in ds if any(days == d)]
        for d in used:
            weights[i, days == d] = 1/(len(used)*sum(days == d))
    movable = [v for v in groups.values() if len(set(cue[v])) == 2]
    print("mixed files and pairs", len(movable), sum(map(len, movable)))
    obs = weights@gain
    extreme = np.zeros(2)
    rng = np.random.default_rng(223)
    for _ in range(999):
        rot = cue.copy()
        for v in movable:
            rot[v] = np.roll(cue[v], rng.integers(len(v)))
        null, _ = predict(rot)
        extreme += weights@(cost[:, 0]-(y-null)**2) >= obs-1e-12
    print("rotation tails", (1+extreme)/1000)


def audit(root, pairs, probabilities, details):
    import soundfile as sf
    from scipy import signal, ndimage

    def shape(f, t):
        k = round(t*96000/SEC)
        if k < 2880 or k+2880 > len(f):
            return None
        f.seek(k-2880)
        pulse = signal.sosfiltfilt(sos, f.read(5760, always_2d=True)[:, 0])
        power = ndimage.uniform_filter1d(pulse**2, 24)
        j = 2688+np.argmax(power[2688:3073])
        if power[j] <= 0 or power[j] < 16*np.median(power):
            return None
        return pulse[j-67:j+67]

    def match(a, b):
        windows = np.lib.stride_tricks.sliding_window_view(b, 96)
        return np.max(abs(windows@a[19:-19]) / np.maximum(
            np.linalg.norm(windows, axis=1)*np.linalg.norm(a[19:-19]), 1e-18))

    sos = signal.butter(4, [3000, 20000], fs=96000, output="sos", btype="bandpass")
    base, new, beta = probabilities
    clean = np.zeros(len(pairs), bool)
    by_file = defaultdict(list)
    for i, p in enumerate(pairs):
        if p.day in REMOTE:
            by_file[p.rec].append(i)
    counts, gains = defaultdict(Counter), defaultdict(list)
    for name in sorted(FILES):
        if not name.endswith(".WAV"):
            continue
        rec = Path(name).stem
        with sf.SoundFile(checked(root, name)) as f:
            if f.samplerate != 96000:
                raise ValueError(name)
            n = counts[rec[:6]]
            n["recordings"] += 1
            for i in by_file[rec]:
                p = pairs[i]
                n["cases"] += 1
                waves = [shape(f, t) for c in (p.a, p.b) for t in c.times[:2]]
                if any(w is None for w in waves):
                    n["weak"] += 1
                    continue
                a, b, c, d = waves
                within = min(match(a, b), match(c, d))
                across = max(match(x, z) for x in (a, b) for z in (c, d))
                if details:
                    print("audio", rec, p.a.row, p.b.row, within, across)
                if within < .65:
                    n["unstable"] += 1
                elif across >= .55:
                    n["similar"] += 1
                else:
                    clean[i] = True
                    n["pass"] += 1
                    n["interleaved"] += int(p.a.times[1] > p.b.t)
                    n["echo"] += int(abs(p.a.gap-p.b.gap) <= EPS)
                    y = int(p.b.gap <= FAST)
                    gains[p.day].append((base[i]-y)**2-(new[i]-y)**2)
    for d, n in counts.items():
        print("waveforms", d, dict(n), "gain", np.mean(gains[d]) if gains[d] else "NA")


    anonymous_controls(pairs, base, new, beta, clean)


def anonymous_controls(pairs, base, new, beta, clean):
    """Exploratory challenges after primary scoring. Hold the anonymous fit fixed."""
    rng = np.random.default_rng(224)
    for d in REMOTE+[BIRTH]:
        group = [i for i, p in enumerate(pairs) if p.day == d]
        by_rec = defaultdict(list)
        for j, i in enumerate(group):
            by_rec[pairs[i].rec].append(j)
        cue = np.array([pairs[i].a.gap <= FAST for i in group], float)
        y = np.array([pairs[i].b.gap <= FAST for i in group], float)
        brier = (base[group]-y)**2
        odds = np.log(new[group]/(1-new[group]))-beta*cue
        shifts = np.tile(cue, (1001, 1))
        for v in by_rec.values():
            k = rng.integers(len(v), size=(999, 1))
            shifts[1, v] = np.roll(cue[v], 1)
            shifts[2:, v] = cue[v][(np.arange(len(v))-k) % len(v)]
        gains = brier-(expit(odds+beta*shifts)-y)**2
        for label, keep in [("all", np.ones(len(group), bool)), ("audio", clean[group])]:
            if not any(keep):
                continue
            g = gains[:, keep].mean(1)
            drop = []
            for v in by_rec.values():
                ok = keep.copy()
                ok[v] = False
                if any(ok) and any(keep[v]):
                    drop.append(gains[0, ok].mean())
            ok = keep & [abs(pairs[i].a.gap-pairs[i].b.gap) > EPS for i in group]
            print("control", d, label, "records", sum(any(keep[v]) for v in by_rec.values()),
                  "gain/prior", g[0], g[1], "tail", (1+sum(g[2:] >= g[0]-1e-12))/1000,
                  "deletion", (float(min(drop)), float(max(drop))) if drop else "NA",
                  "without near-matches", sum(ok), gains[0, ok].mean() if any(ok) else "NA")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--anonymous", action="store_true")
    args = parser.parse_args()
    pairs = select(recordings(args.root, args.anonymous), args.anonymous)
    if args.anonymous:
        probs = evaluate(pairs, True, args.details)
        audit(args.root, pairs, probs, args.details)
    else:
        evaluate(pairs, details=args.details)
        largest = Counter(p.day for p in pairs if p.day in DEV).most_common(1)[0][0]
        print("refit without", largest)
        evaluate([p for p in pairs if p.day != largest], omit=largest)
