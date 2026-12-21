"""Audit the next marked start in the frozen #501 pairs. Python 3.12."""
import csv
import sys
from collections import defaultdict
from decimal import Decimal
from hashlib import sha256
from itertools import product
from pathlib import Path
from statistics import mean
from typing import NamedTuple

S01 = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
S19A = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
SEC = 1_000_000_000


class Call(NamedTuple):
    row: int
    rec: str
    label: str
    start: int
    gaps: tuple

    def at(self, click):
        if not 1 <= click <= len(self.gaps)+1:
            raise ValueError(self.row)
        return self.start + sum(self.gaps[:click-1])

    @property
    def focal(self):
        return self.label == "1"


def ns(x):
    return round(Decimal(x)*SEC)


def read(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(path)
    with path.open(encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            role = r["Whale"] if digest == S01 else {"1.0": "1", "0.0": "0"}.get(r["Focal"])
            if role is not None and int(r["nClicks"]) <= 41:
                g = tuple(ns(r[f"ICI{j}"]) for j in range(1, int(r["nClicks"])))
                yield Call(i, r["REC"], role, ns(r["TsTo"]), g)


def trusted(x, rows, retag):
    def close(y, tol):
        return len(y.gaps) == len(x.gaps) and all(
            abs(a-b) <= tol for a, b in zip(x.gaps, y.gaps))

    if any(y.rec[:5] == x.rec[:5] and y.rec[:6] != x.rec[:6]
           and close(y, 2_000_000) for y in rows):
        return False
    m = [y for y in retag if y.rec[:6] == x.rec[:6] and abs(x.start-y.start) <= 10_000_000
         and close(y, 1_000_000)]
    return len(m) == 1 and m[0].focal == x.focal


def observe(x, click, block, valid, common):
    anchor = x.at(click)
    shared = x.at(click-1) + SEC//10
    t = shared if common else anchor
    end = x.start + sum(x.gaps)
    if max(y.start+sum(y.gaps) for y in block) < t+2*SEC:
        return "edge"
    future = sorted((y.start-t, y) for y in block if y != x and t <= y.start <= t+2*SEC)
    if future and (not future[0][0] or len(future) > 1 and future[0][0] == future[1][0]):
        return "tied"
    if future and not valid(future[0][1]):
        return "disputed"
    first = future[0][1] if future else None
    other = next((lag for lag, y in future if y.focal != x.focal), 2*SEC)
    switch = int(bool(first and first.focal != x.focal))
    any_role = int(bool(first and first.label != x.label))
    between = [y.row for y in block if y != x and min(anchor, shared) < y.start <= max(anchor, shared)]
    wait = future[0][0] if switch else 2*SEC
    return (first.row if first else 0, switch, any_role, other/SEC, wait/SEC,
            int(bool(first and first.start < end)), between)


def compare(groups):
    if not groups:
        return "no support"
    scores = {d: mean(v) for d, v in groups.items()}
    top = max(groups, key=lambda d: (len(groups[d]), d))
    rest = [x for d, x in scores.items() if d != top]
    vals = list(scores.values())
    p = sum(sum(s*v for s, v in zip(signs, vals)) >= sum(vals)-1e-12
            for signs in product((-1, 1), repeat=len(vals))) / 2**len(vals)
    return len(vals), mean(vals), p, top, mean(rest) if rest else None


def run(s01, s19a):
    plan = Path(__file__).with_name("floor-after-gap-plan.md").read_text(encoding="utf-8")
    pairs = [list(map(int, l.split())) for l in plan.splitlines() if l[:1].isdigit()]
    rows = {x.row: x for x in read(s01, S01)}
    retag = list(read(s19a, S19A))
    blocks = defaultdict(list)
    for x in rows.values():
        blocks[x.rec].append(x)

    def valid(x):
        return trusted(x, rows.values(), retag)

    if len(pairs) != 15 or len({i for x, y, _ in pairs for i in (x, y)}) != 30:
        raise ValueError("Check pair manifest")
    for common in (False, True):
        print("clock", "100ms" if common else "arrival")
        groups = defaultdict(list)
        for i, j, k in pairs:
            a, b = rows[i], rows[j]
            assert a.rec[:6] == b.rec[:6] and a.focal == b.focal and valid(a) and valid(b)
            assert a.gaps[k-2] >= SEC//10 > max(b.gaps[7:k-1])
            obs = [observe(x, k, blocks[x.rec], valid, common) for x in (a, b)]
            print("pair", i, j, *obs)
            if all(isinstance(x, tuple) for x in obs):
                groups[a.rec[:6]].append(obs)
        for d, data in sorted(groups.items()):
            print("tag", d, len(data), [sum(pair[i][1] for pair in data) for i in (0, 1)])
        for k, metric in enumerate(("switch", "any-label", "old-wait", "first-wait"), 1):
            direction = 1 if k <= 2 else -1
            print(metric, compare({d: [direction*(a[k]-b[k]) for a, b in v]
                                   for d, v in groups.items()}))


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
