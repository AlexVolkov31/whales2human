"""Audit whether two local annotation streams agree about what comes next."""
import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from statistics import mean

S01 = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
TAGS = "106a 114b 119a 061b 078a 085a 090a".split()
S = 10_000_000


@dataclass(frozen=True)
class Call:
    row: int
    rec: str
    start: int
    gaps: tuple
    wearer: bool

    @property
    def tag(self):
        return self.rec[2:6]


def read(path):
    if sha256(path.read_bytes()).hexdigest() != S01:
        raise ValueError("Check S01 version")
    calls, groups = {}, defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            if r["REC"][2:5] not in {t[:3] for t in TAGS}:
                continue
            g = tuple(round(float(r[f"ICI{j}"])*S) for j in range(1, int(r["nClicks"])))
            c = Call(i, r["REC"], round(float(r["TsTo"])*S), g, r["Whale"] == "1")
            calls[i] = c
            groups[c.rec].append(c)
    for group in groups.values():
        group.sort(key=lambda c: (c.start, c.row))
    wearers = [c for c in calls.values() if c.wearer]
    conflicts = {a.row for a in wearers for b in wearers
                 if a.tag[:3] == b.tag[:3] and a.tag != b.tag
                 and len(a.gaps) == len(b.gaps)
                 and all(abs(x-y) < S//500 for x, y in zip(a.gaps, b.gaps))}
    return calls, groups, conflicts

LEDGER = "c8390504c47f13911dbff2ccbed4328e0d79ae7a0a780b981805d02fdcc94945"


def successors(a, group, post):
    # Keep delays relative to each anchor. No global clock fit for successors.
    clock = a.start + (sum(a.gaps) if post else 0)
    window = (8 if post else 2)*S
    if group[-1].start-clock < window:
        return "boundary", []
    if any(z != a and min(abs(z.start-a.start), abs(z.start-clock)) <= S//100 for z in group):
        return "tie", []
    after = [(z.start-clock, z) for z in group if z.start > clock]
    if after[0][0] > window:
        return "", []
    if len(after) > 1 and after[1][0]-after[0][0] <= S//100:
        return "tie", []
    return "", [item for item in after if item[0] <= window]


def agrees(x, y, ms=50, gap=2):
    if not x or not y or abs(x[0]-y[0]) > ms*(S//1000):
        return False
    a, b = x[1].gaps, y[1].gaps
    return len(a) == len(b) and all(abs(i-j) <= gap*(S//1000) for i, j in zip(a, b))


def look(a, b, groups, post):
    left, xs = successors(a, groups[a.rec], post)
    right, ys = successors(b, groups[b.rec], post)
    if left or right:
        return left or right, None
    if not xs and not ys:
        return "neither", None
    x, y = xs[0] if xs else None, ys[0] if ys else None
    skip = 0
    if x and y and abs(x[0]-y[0]) > S//20:
        early, later = (xs, y) if x[0] < y[0] else (ys, x)
        hits = [z.row for d, z in early[1:] if agrees((d, z), later)]
        if len(hits) == 1:
            skip = hits[0]
    return "", (a, b, x, y, skip)


def report(name, sample, groups, rows, post):
    by_pair, days = defaultdict(list), defaultdict(list)
    counts = Counter()
    for a, b in sample:
        reason, trial = look(a, b, groups, post)
        if reason:
            counts[reason] += 1
            if rows:
                print("row", name, a.row, b.row, reason, sep=",")
        else:
            by_pair[a.tag, b.tag].append(trial)
    for pair, trials in sorted(by_pair.items()):
        trials.sort(key=lambda t: (t[0].start, t[0].row))
        for (a, b, x, y, skip), other in zip(trials, trials[1:]+trials[:1]):
            same_time = bool(x and y and abs(x[0]-y[0]) <= S//20)
            values = (agrees(x, y), same_time, agrees(x, y, 100, 5),
                      agrees(x, other[3]), bool(skip), not (x and y))
            days[pair[0][:3]].append(values)
            if rows:
                def unpack(z):
                    return (z[1].row, z[0]) if z else (0, 0)
                print("row", name, a.row, b.row, "score", *unpack(x), *unpack(y),
                      skip, *map(int, values), sep=",")
    print(name, "anchors", len(sample), "losses", dict(counts))
    scores, controls = {}, []
    for day, v in sorted(days.items()):
        sums = [sum(col) for col in zip(*v)]
        print(day, len(v), "strict timing relaxed rotated skip single", *sums)
        scores[day] = sums[0]/len(v)
        controls.append(sums[3]/len(v))
    if days:
        print("mean", mean(scores.values()), "decoy", mean(controls),
              "drop", {k: mean(x for j, x in scores.items() if j != k)
                       for k in scores if len(scores) > 1})


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dialogues", type=Path)
    p.add_argument("ledger", type=Path)
    p.add_argument("--rows", action="store_true")
    p.add_argument("--after-end", action="store_true")
    args = p.parse_args()
    calls, groups, conflicts = read(args.dialogues)
    if sha256(args.ledger.read_bytes()).hexdigest() != LEDGER:
        raise ValueError("Use the pinned LF ledger from T-66")
    all_pairs, selected = [], []
    with args.ledger.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            pair = calls[int(r["left"])], calls[int(r["right"])]
            all_pairs.append(pair)
            if r["status"] in {"left", "right"}:
                selected.append(pair)
    screened = [(a, b) for a, b in selected if not {a.row, b.row} & conflicts]
    for name, sample in [("single", selected), ("all", all_pairs), ("screened", screened)]:
        report(name, sample, groups, args.rows, args.after_end)


if __name__ == "__main__":
    main()
