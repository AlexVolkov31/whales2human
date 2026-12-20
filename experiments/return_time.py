"""T02. Hold out each date to predict the timing of a marked wearer return."""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import accumulate
from math import comb
from pathlib import Path

import numpy as np

SHA = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
DAYS = dict(zip("106a 114b 119a 061b 078a 085a 090a".split(),
                "2014-04-16 2014-04-24 2014-04-29 2015-03-02 2015-03-19 2015-03-26 2015-03-31".split()))
S = 10_000_000  # integer ticks per second for boundary comparisons


@dataclass
class Call:
    row: int
    rec: str
    wearer: bool
    start: int
    gaps: tuple

    @property
    def end(self):
        return self.start + sum(self.gaps)


def read(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise SystemExit("Expected the pinned S01 file with original line endings")
    clips, other = defaultdict(list), defaultdict(list)
    skipped = 0
    with path.open(encoding="utf-8", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            tag = r["REC"][2:6]
            if tag[:3] not in {k[:3] for k in DAYS}:
                skipped += 1
                continue
            gaps = tuple(round(float(r[f"ICI{j}"]) * S) for j in range(1, int(r["nClicks"])))
            call = Call(i, r["REC"], r["Whale"] == "1", round(float(r["TsTo"]) * S), gaps)
            if tag in DAYS:
                clips[call.rec].append(call)
            else:
                other[tag[:3]].append(call)
    calls = [c for group in clips.values() for c in group]
    print("Outside development", skipped, "other tag rows", sum(map(len, other.values())))
    print("Selected tags", len(DAYS), "REC", len(clips), "calls", len(calls),
          "clicks", sum(len(c.gaps) + 1 for c in calls), "B", sum(c.wearer for c in calls))
    # Only wearer vs wearer constitutes a credit conflict across tags.
    disputed = {c.row for c in calls if c.wearer for d in other[c.rec[2:5]]
                if d.wearer and len(c.gaps) == len(d.gaps)
                and all(abs(x-y) < S//500 for x, y in zip(c.gaps, d.gaps))}
    print("Disputed B rows", len(disputed))
    return clips, disputed


@dataclass
class Event:
    day: str
    rec: str
    rows: tuple  # previous B, latest B, A, next B
    x: tuple
    wait: float


def opportunities(clip, disputed, flow):
    calls = sorted(clip, key=lambda c: (c.start, c.row))
    starts = Counter(c.start for c in calls)
    marks = [(c.row, t) for c in calls for t in accumulate(c.gaps, initial=c.start)]

    def crowded(c, t):
        return any(i != c.row and abs(t-u) <= S//100 for i, u in marks)

    bs = [i for i, c in enumerate(calls) if c.wearer]
    for j, i in enumerate(bs):
        b = calls[i]
        stop = bs[j+1] if j+1 < len(bs) else len(calls)
        if starts[b.start] > 1:
            flow["tied B"] += 1
            continue
        if i+1 == stop:
            flow["no A before next B or clip end"] += 1
            continue
        a = calls[i+1]
        t = a.start + 4*S//10
        if starts[a.start] > 1:
            flow["tied A"] += 1
            continue
        if not j or a.start - b.start > 8*S or a.start - calls[bs[j-1]].start > 16*S:
            flow["insufficient recent history"] += 1
            continue
        prev = calls[bs[j-1]]
        if starts[prev.start] > 1 or any(c.row in disputed for c in (prev, b)):
            flow["ambiguous history"] += 1
            continue
        if not b.gaps or max(prev.end, b.end) > a.start:
            flow["missing B gap or overlapping history"] += 1
            continue
        if stop < len(calls) and calls[stop].start <= t:
            flow["B already started by freeze"] += 1
            continue
        if not a.gaps or not 0 < a.gaps[0] <= t-a.start:
            flow["no usable gap by freeze"] += 1
            continue
        if crowded(a, a.start) or crowded(a, a.start+a.gaps[0]):
            flow["competing cue mark"] += 1
            continue

        nearby = [c for c in calls[:i+1] if a.start-8*S <= c.start < a.start]
        n = sum(c.wearer for c in nearby)
        x = ((b.start-prev.start)/S, (t-b.start)/S, b.gaps[0]/S, (b.end-b.start)/S,
             n, len(nearby)-n, a.gaps[0]/S)

        if stop == len(calls):
            flow["no later B in REC"] += 1
            continue
        y = calls[stop]
        if y.start-t > 8*S:
            flow["B outside horizon"] += 1
            continue
        if y.row in disputed or crowded(y, y.start):
            flow["disputed or crowded return"] += 1
            continue
        flow["scored"] += 1
        yield Event(DAYS[a.rec[2:6]], a.rec, (prev.row, b.row, a.row, y.row), x, (y.start-t)/S)


def fit(train, size):
    x = np.array([e.x[:size] for e in train])
    y = np.array([e.wait for e in train])
    mu, sd = x.mean(0), x.std(0)
    sd[sd == 0] = 1
    z = (x-mu)/sd
    beta = np.linalg.solve(z.T @ z + np.eye(size), z.T @ (y-y.mean())) / sd
    return beta, y.mean() - mu @ beta


def evaluate(events, rows=False):
    gains, rotation, errors = [], [], []
    print("date          n  base_ms  plus_ms  gain_ms  slope  movable  real_ms  shifted_ms")
    for day in sorted({e.day for e in events}):
        tr = [e for e in events if e.day != day]
        te = [e for e in events if e.day == day]
        x = np.array([e.x for e in te])
        y = np.array([e.wait for e in te])
        errs = []
        for size in (6, 7):
            beta, intercept = fit(tr, size)
            raw = x[:, :size] @ beta + intercept
            errs.append(1000 * (raw.clip(0, 8) - y))
        base, plus = np.abs(errs).mean(axis=1)
        errors.append((base, plus))
        gains.append((base-plus, beta[-1]))
        # Shift each clip's cue sequence. Other inputs and fitted model stay fixed.
        loc = defaultdict(list)
        for i, e in enumerate(te):
            loc[e.rec].append(i)
        moved = []
        for ix in loc.values():
            if len(ix) < 2:
                continue
            cue = x[ix, -1]
            real = np.abs(errs[1][ix])
            shifted = []
            for k in range(1, len(ix)):
                pred = raw[ix] + beta[-1] * (np.roll(cue, k) - cue)
                shifted.append(1000 * np.abs(pred.clip(0, 8) - y[ix]))
            moved.extend(zip(real, np.mean(shifted, axis=0)))
        control = ""
        if moved:
            real, shifted = np.mean(moved, axis=0)
            rotation.append((real, shifted))
            control = f"{real:9.2f} {shifted:10.2f}"
        print(f"{day} {len(te):4} {base:8.2f} {plus:8.2f} {base-plus:8.2f} "
              f"{beta[-1]:6.3f} {len(moved):8} {control}".rstrip())
        if rows:
            print("prevB,lastB,A,nextB,wait_ms,base_minus_actual_ms,plus_minus_actual_ms")
            for e, u, v in zip(te, *errs):
                print(*e.rows, f"{1000*e.wait:.4f}", f"{u:.4f}", f"{v:.4f}", sep=",")
    base, plus = np.mean(errors, axis=0)
    print(f"Equal-date MAE {base:.3f} vs {plus:.3f} ms")
    delta, slopes = np.transpose(gains)
    n, wins = np.count_nonzero(delta), np.count_nonzero(delta > 0)
    p = sum(comb(n, k) for k in range(wins, n+1)) / 2**n
    print(f"Mean gain {delta.mean():.3f} ms, median slope {np.median(slopes):.3f}, "
          f"wins {wins}/{n}, one-sided sign p={p:.5f}")
    if rotation:
        real, shifted = np.mean(rotation, axis=0)
        print(f"Movable dates {len(rotation)}, real {real:.3f} vs shifted {shifted:.3f} ms")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dialogues", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    clips, disputed = read(args.dialogues)
    flow = Counter()
    events = [e for clip in clips.values() for e in opportunities(clip, disputed, flow)]
    assert len({e.rows[-1] for e in events}) == len(events)
    for reason, count in flow.items():
        print(reason, count)
    print("Scored REC", len({e.rec for e in events}))
    evaluate(events, args.rows)
    counts = Counter(e.day for e in events)
    largest = min(counts, key=lambda d: (-counts[d], d))
    print("Remove and refit without", largest)
    evaluate([e for e in events if e.day != largest])
    # Post hoc timing sensitivity only. Keep the original clocks and fit afresh.
    buffered = [e for e in events if e.wait > 0.050]
    print("Sensitivity excluding returns in first 50 ms", len(events)-len(buffered), "excluded")
    evaluate(buffered)


if __name__ == "__main__":
    main()
