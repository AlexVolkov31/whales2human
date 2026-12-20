"""W04 with clan-matched controls and a separate positive return-time test."""
import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
from itertools import accumulate, product
from math import log
from pathlib import Path
from statistics import mean

HASH = ["96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf",
        "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"]
TAGS = "106a 114b 119a 061b 078a 085a 090a".split()
S = 10_000_000


def read(path, source):
    if sha256(path.read_bytes()).hexdigest() != HASH[source]:
        raise ValueError("Expected pinned archive")
    with path.open(encoding="utf-8-sig", newline="") as f:
        yield from enumerate(csv.DictReader(f), 2)


@dataclass
class Case:
    row: int
    date: str
    clan: str
    gaps: tuple
    value: float
    age: int = 0
    multiple: bool = False
    prior: int = 0
    target: int = 0

    def sharp(self):
        x, y, z = self.gaps[:3]
        return 6*z < x+y

    def distance(self, other):
        return sum(log(a/b)**2 for a, b in zip(self.gaps[:2], other.gaps[:2]))

    def compatible(self, other):
        if self.multiple != other.multiple or max(self.age, other.age) > 2*min(self.age, other.age):
            return False
        return all(100*max(a, b) <= 115*min(a, b) for a, b in zip(self.gaps[:2], other.gaps[:2]))


def eligible(g):
    return len(g) >= 3 and min(g[:2]) >= 2200000 and 150000 <= g[2] < 1600000


def pacific(path):
    cases, totals = [], Counter()
    for i, row in read(path, 0):
        name = row["clan_name"]
        totals[name] += 1
        g = []
        for k in range(1, 31):
            gap = round(float(row[f"ICI{k}"] or 0)*S)
            if gap <= 0:
                break
            g.append(gap)
        if eligible(g):
            cases.append(Case(i, row["date"], name, tuple(g), int(len(g) >= 6)))
    print("S02 rows by clan", dict(totals))
    return cases, sorted(totals)


def returns(path):
    clips, others, lost = defaultdict(list), defaultdict(list), Counter()
    for i, row in read(path, 1):
        tag = row["REC"][2:6]
        if tag[:3] not in {t[:3] for t in TAGS}:
            continue
        g = tuple(round(float(row[f"ICI{k}"])*S) for k in range(1, int(row["nClicks"])))
        if tag in TAGS:
            clips[row["REC"]].append((round(float(row["TsTo"])*S), i, row["Whale"] == "1", g))
        elif row["Whale"] == "1":
            others[tag[:3]].append(g)
    out = []
    for rec, clip in clips.items():
        seq = sorted(clip)
        marks = [(t, i) for s, i, _, g in seq for t in accumulate(g, initial=s)]
        disputed = {i for _, i, b, g in seq if b for h in others[rec[2:5]]
                    if len(h) == len(g) and all(abs(x-y) < S//500 for x, y in zip(h, g))}
        starts = Counter(s for s, *_ in seq)

        def crowded(row, times):
            return any(i != row and abs(t-u) <= S//100 for t in times for u, i in marks)

        seen = set()
        for j, (s, i, b, g) in enumerate(seq):
            if b:
                continue
            if not eligible(g):
                lost["outside gates"] += 1
                continue
            opening = list(accumulate(g[:3], initial=s))
            freeze = opening[-1]
            history = [c for c in seq[:j] if c[2] and c[0] >= s-8*S]
            if not history:
                lost["no recent wearer"] += 1
                continue
            prev, prior = history[-1][:2]
            if (prior in disputed or starts[prev] > 1 or starts[s] > 1 or
                    any(t+sum(h) > s for t, _, _, h in seq[:j]) or
                    (j+1 < len(seq) and seq[j+1][0] <= freeze) or crowded(i, opening)):
                lost["ambiguous, overlapping or already started"] += 1
                continue
            future = next((r for r in seq[j+1:] if r[2]), None)
            if not future or future[0] > freeze+8*S:
                lost["missing" if not future else "late"] += 1
                continue
            end, target = future[:2]
            if target in disputed or crowded(target, [end]):
                lost["ambiguous target"] += 1
                continue
            if target in seen:
                lost["repeated target"] += 1
                continue
            seen.add(target)
            out.append(Case(i, rec[2:6], "return", g, (end-freeze)/S, freeze-prev,
                            len(history) > 1, prior, target))
    print("Non-wearer candidates", len(out)+lost.total(), "excluded", dict(lost))
    return out


def evaluate(label, cases, details, rotate=False):
    day, effects, shifts = defaultdict(list), defaultdict(list), {}
    for c in cases:
        day[c.date].append(c)
    sharp = [c for c in cases if c.sharp()]
    counts = [len(sharp), len(cases)-len(sharp)]
    targets, expected, controls = [], [], []
    for d, group in sorted(day.items()):
        pairs = []
        for a in group:
            if not a.sharp():
                continue
            peers = sorted((b for b in group if not b.sharp() and a.compatible(b)),
                           key=lambda b: (a.distance(b), b.row))[:3]
            if details:
                print(label, d, a.row, a.prior, a.target, a.value,
                      ",".join(f"{b.row}:{b.value}" for b in peers) or "unmatched")
            if not peers:
                continue
            targets.append(a.value)
            expected.append(mean(b.value for b in peers))
            controls.extend(b.row for b in peers)
            effects[d].append(targets[-1]-expected[-1])
            pairs.append((group.index(a), [group.index(b) for b in peers]))
        if rotate and pairs:
            def effect(k):
                def y(i):
                    return group[(i+k) % len(group)].value
                return mean(y(a)-mean(y(b) for b in bs) for a, bs in pairs)
            shifts[d] = mean(effect(k) for k in range(1, len(group)))
    print(label, "sharp/mild", counts, "matched", len(targets), "peers distinct/slots",
          len(set(controls)), len(controls), "observed/expected sums", sum(targets), round(sum(expected), 5))
    if effects:
        z = {d: mean(v) for d, v in effects.items()}
        big = min(effects, key=lambda d: (-len(effects[d]), TAGS.index(d) if d in TAGS else d))
        after = [v for k, v in z.items() if k != big]
        print("dates", len(z), "gain", round(mean(z.values()), 6), "drop", big,
              round(mean(after), 6) if after else "NA", "shift", round(mean(shifts.values()), 6) if shifts else "NA")
        if details:
            print("date effects", {d: (len(effects[d]), round(v, 5)) for d, v in z.items()})


def no_reuse(cases):
    """Post hoc challenge on PALI only. Each tiny date is solved exhaustively."""
    by_day = defaultdict(list)
    for c in cases:
        if c.clan == "PALI":
            by_day[c.date].append(c)
    for date, group in sorted(by_day.items()):
        sharp = [a for a in group if a.sharp()]
        if not sharp:
            continue
        possible = [[None]+[b for b in group if not b.sharp() and a.compatible(b)] for a in sharp]
        solutions = []
        for assignment in product(*possible):
            pairs = [(a, b) for a, b in zip(sharp, assignment) if b is not None]
            if len({b.row for _, b in pairs}) != len(pairs):
                continue
            solutions.append((-len(pairs), sum(a.distance(b) for a, b in pairs),
                              [(a.row, b.row) for a, b in sorted(pairs, key=lambda p: p[0].row)],
                              sum(a.value-b.value for a, b in pairs)))
        n, _, pairs, diff = min(solutions)
        extremes = [v for k, _, _, v in solutions if k == n]
        lost = sorted({a.row for a in sharp} - {i for i, _ in pairs})
        print("Single", date, pairs, "lost", lost, "excess", diff, "range", min(extremes), max(extremes))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pacific", type=Path)
    p.add_argument("dialogues", type=Path)
    p.add_argument("--rows", action="store_true")
    args = p.parse_args()
    cases, names = pacific(args.pacific)
    evaluate("pooled", cases, args.rows)
    for name in names:
        evaluate(name, [c for c in cases if c.clan == name], args.rows, True)
    evaluate("return", returns(args.dialogues), args.rows)
    no_reuse(cases)


if __name__ == "__main__":
    main()
