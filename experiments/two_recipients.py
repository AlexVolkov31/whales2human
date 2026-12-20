"""A choice between two other local voices after a split opening."""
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
    role: str

    @property
    def wearer(self):
        return self.role == "1"

    @property
    def fifth(self):
        return self.start+sum(self.gaps[:4])

    @property
    def end(self):
        return self.start+sum(self.gaps)

    def split(self):
        if len(self.gaps) < 4:
            return False
        a, b, c, d = self.gaps[:4]
        return (min(a, b, c, d) > 0 and 2*min(a, b) >= 3*max(c, d)
                and 2*max(a, b) <= 3*min(a, b) and 2*max(c, d) <= 3*min(c, d))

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
            c = Call(i, r["REC"], round(float(r["TsTo"])*S), g, r["Whale"])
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

def excluded(groups, conflicts):
    bad = conflicts.copy()
    for rows in groups.values():
        marks = [(t, x.row) for x in rows for t in accumulate(x.gaps, initial=x.start)]
        bad.update(x.row for x in rows if any(i != x.row and abs(x.start-t) <= S//100
                                              for t, i in marks))
    return bad


def summary(gain, null):
    if gain:
        print("gain", gain, "mean", mean(gain.values()), "rotation", mean(null))
        if len(gain) > 1:
            print("deletions", {d: mean(v for t, v in gain.items() if t != d) for d in gain})

def ledger(path, calls):
    digest = "c8390504c47f13911dbff2ccbed4328e0d79ae7a0a780b981805d02fdcc94945"
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("Use T-66 at 908d0ed with LF endings")
    with path.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            yield r["status"], calls[int(r["left"])], calls[int(r["right"])]


def closer(g, a, b):
    def distance(x):
        return sum(log(u/v)**2 for u, v in zip(g[:4], x.gaps[:4]))
    return a if distance(a) <= distance(b) else b


def screen(rows, bad, flow):
    for i, x in enumerate(rows):
        if not x.split():
            continue
        previous = {}
        for z in reversed(rows[:i]):
            if x.start-z.start > 30*S:
                break
            if z.role != x.role:
                previous.setdefault(z.role, z)
        if len(previous) < 2:
            flow["one_or_none"] += 1
            continue
        a, b = list(previous.values())[:2]
        y = rows[i+1] if i+1 < len(rows) else None
        if min(len(a.gaps), len(b.gaps)) < 4:
            flow["short"] += 1
        elif any(z.end >= x.start for z in rows[:i]):
            flow["active"] += 1
        elif y and y.start <= x.fifth:
            flow["intervening"] += 1
        elif not y or y.start-x.fifth > 8*S or y.role not in (a.role, b.role):
            flow["no_choice"] += 1
        elif any(z.row in bad for z in (a, b, x, y)):
            flow["screen"] += 1
        else:
            flow["scored"] += 1
            yield x, a, b, y


def two_views(path, calls, groups, bad, detail):
    flow = Counter()
    for status, x, y in ledger(path, calls):
        if status != "neither":
            continue
        probes = []
        for z in [x, y]:
            rows = groups[z.rec]
            k = rows.index(z)
            hist = next((c for c in reversed(rows[:k]) if c.wearer), None)
            later = next((c for c in rows[k+1:] if c.wearer), None)
            if not z.split():
                reason = "shape"
            elif not hist or z.start-hist.start > 30*S or len(hist.gaps) < 4:
                reason = "history"
            elif (any(c.end >= z.start for c in rows[:k]) or
                  any(c.start <= z.fifth for c in rows[k+1:])):
                reason = "busy"
            elif not later or later.start-z.fifth > 8*S:
                reason = "target"
            elif any(c.row in bad for c in [hist, z, later]):
                reason = "screen"
            else:
                probes.append((z.start-hist.start, hist, later.start-z.fifth, later))
                continue
            flow[reason] += 1
            break
        if len(probes) < 2:
            continue
        (age1, a, t, h), (age2, b, u, j) = sorted(probes, key=lambda v: v[0])
        if abs(t-u) <= S//20:
            flow["tie"] += 1
            continue
        g = [(e+f)/2 for e, f in zip(x.gaps[:4], y.gaps[:4])]
        winner = a if t < u else b
        flow["scored"] += 1
        flow["pattern"] += int(closer(g, a, b) == winner)
        flow["recent"] += int(a == winner)
        if detail:
            print("pair", x.row, y.row, a.row, b.row, h.row, j.row, winner.row, sep=",")
    print("two views", dict(flow))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("s01", type=Path)
    p.add_argument("pairs", type=Path)
    p.add_argument("--rows", action="store_true")
    args = p.parse_args()
    calls, groups, conflicts = read(args.s01)
    bad = excluded(groups, conflicts)
    trials, flow = defaultdict(list), Counter()
    for rows in groups.values():
        if rows[0].tag in TAGS:
            trials[rows[0].tag].extend(screen(rows, bad, flow))
    print("main", dict(flow))
    gains, null = {}, []
    for d in TAGS:
        v = sorted(trials[d], key=lambda t: (t[0].start, t[0].row))
        scores = []
        for (x, a, b, y), decoy in zip(v, v[1:]+v[:1]):
            hit = int(closer(x.gaps, a, b).role == y.role)
            base = int(a.role == y.role)
            alt = int(closer(decoy[0].gaps, a, b).role == y.role)
            both = int(a.split() and b.split())
            scores.append((hit, base, alt, int(hit != base), both, both*hit, both*base))
            if args.rows:
                print("row", d, x.row, a.row, b.row, y.row, hit, base, alt, both, sep=",")
        if scores:
            totals = list(map(sum, zip(*scores)))
            print(d, len(v), "shape recent rotated switches both-hit-base", *totals)
            gains[d] = (totals[0]-totals[1])/len(v)
            null.append((totals[2]-totals[1])/len(v))
    summary(gains, null)
    two_views(args.pairs, calls, groups, bad, args.rows)


if __name__ == "__main__":
    main()
