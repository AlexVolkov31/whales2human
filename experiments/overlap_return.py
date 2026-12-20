"""Repeat a prior pattern after an overlapping or slightly later start."""
from itertools import accumulate
from math import log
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


def repeats(a, b):
    return int(len(a.gaps) == len(b.gaps) and all(
        20*max(x, y) <= 23*min(x, y) for x, y in zip(a.gaps, b.gaps)))


@dataclass(frozen=True)
class Trial:
    a: Call
    c: Call
    rows: tuple
    delta: int
    prior: int
    isolated: bool

    def score(self):
        return repeats(self.a, self.c)


def screen(group, conflicts, counts):
    times = [(t, c.row) for c in group for t in accumulate(c.gaps, initial=c.start)]
    bad = {c.row for c in group if any(
        j != c.row and abs(t-c.start) <= S//100 for t, j in times)}
    for i, (a, b) in enumerate(zip(group, group[1:])):
        if not a.wearer or b.wearer or b.start <= a.start:
            continue
        end = a.start+sum(a.gaps)
        delta = b.start-end
        if abs(delta) > S//2:
            continue
        p = next((x for x in reversed(group[:i]) if x.wearer), None)
        c = next((x for x in group[i+2:] if x.wearer), None)
        clock = max(end, b.start)
        if len(a.gaps) < 3:
            counts["short"] += 1
        elif not p or a.start-p.start > 10*S or p.start+sum(p.gaps) >= a.start:
            counts["history"] += 1
        elif any(x.start+sum(x.gaps) >= a.start for x in group[:i]):
            counts["active"] += 1
        elif not c or c.start-clock > 8*S:
            counts["unscored"] += 1
        elif c.start <= clock:
            counts["underway"] += 1
        elif {p.row, a.row, b.row, c.row} & bad:
            counts["crowded"] += 1
        elif {p.row, a.row, c.row} & conflicts:
            counts["disputed"] += 1
        else:
            counts["overlap" if delta < 0 else "later"] += 1
            yield Trial(a, c, (p.row, a.row, b.row, c.row), delta,
                        repeats(p, a), c == group[i+2])


def compare(xs):
    available = [x for x in xs if x.delta >= 0]
    for x in xs:
        if x.delta >= 0:
            continue
        choices = []
        for y in available:
            if x.prior != y.prior or len(x.a.gaps) != len(y.a.gaps):
                continue
            a, b = sum(x.a.gaps), sum(y.a.gaps)
            if 4*max(a, b) <= 5*min(a, b):
                cost = abs(log(a/b))+abs(abs(x.delta)-y.delta)/S
                choices.append((cost, y.a.row, y))
        if choices:
            peer = min(choices)[2]
            available.remove(peer)
            yield x, peer


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dialogues", type=Path)
    p.add_argument("--rows", action="store_true")
    args = p.parse_args()
    _, groups, conflicts = read(args.dialogues)
    counts, by_tag = Counter(), defaultdict(list)
    for group in groups.values():
        if group[0].tag in TAGS:
            by_tag[group[0].tag].extend(screen(group, conflicts, counts))
    print("Flow", dict(counts))
    gains, shifted, used, taken = {}, [], set(), set()
    for tag in TAGS:
        xs = sorted(by_tag[tag], key=lambda x: (x.a.start, x.a.row))
        pairs = dict(compare(xs))
        rotate = {x: repeats(x.a, y.c) for x, y in zip(xs, xs[1:]+xs[:1])}
        assert len({x.c.row for x in xs}) == len(xs)
        assert not used.intersection(x.c.row for x in xs)
        used.update(x.c.row for x in xs)
        raw = [[x.score() for x in xs if (x.delta < 0) == flag] for flag in (True, False)]
        active = [(x, y) for x, y in pairs.items() if x.isolated and y.isolated]
        separate = [(x, y) for x, y in pairs.items() if set(x.rows).isdisjoint(y.rows)]
        unique = []
        for x, y in separate:
            rows = set(x.rows+y.rows)
            if taken.isdisjoint(rows):
                unique.append((x, y))
                taken.update(rows)
        def totals(items):
            return len(items), sum(x.score() for x, y in items), sum(y.score() for x, y in items)
        print(tag, "raw", [(sum(v), len(v)) for v in raw], "pairs", totals(pairs.items()),
              "no intervening start", totals(active), "separate", totals(separate),
              "disjoint", totals(unique))
        if pairs:
            gains[tag] = mean(x.score()-y.score() for x, y in pairs.items())
            shifted.append(mean(rotate[x]-rotate[y] for x, y in pairs.items()))
        if args.rows:
            for x in xs:
                print("row", tag, *x.rows, x.delta, x.prior, int(x.isolated), x.score(),
                      rotate[x], pairs[x].a.row if x in pairs else 0, sep=",")
    if gains:
        print("date differences", gains, "mean", mean(gains.values()), "decoy", mean(shifted))
        print("deletions", {t: mean(v for d, v in gains.items() if t != d)
                            for t in gains if len(gains) > 1})


if __name__ == "__main__":
    main()
