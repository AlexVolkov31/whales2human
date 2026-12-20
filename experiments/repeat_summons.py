"""Does repetition by the same marked role predict prompt reentry?"""
from itertools import accumulate
from math import comb, log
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


@dataclass(frozen=True)
class Probe:
    row: int
    links: tuple
    age: int
    span: int
    history: bool
    hit: int
    activity: int


def candidates(rows, bad, flow):
    for i, a in enumerate(rows):
        if a.wearer or not a.split():
            continue
        prev = next((j for j in range(i-1, -1, -1) if rows[j].wearer), None)
        if prev is None or a.start-rows[prev].start > 15*S:
            flow["history"] += 1
            continue
        p = rows[prev]
        x = next((z for z in reversed(rows[prev+1:i]) if z.role == a.role and z.split()), None)
        b = rows[i+1] if i+1 < len(rows) else None
        if any(z.end >= a.start for z in rows[:i]):
            flow["active"] += 1
        elif b and b.start <= a.fifth:
            flow["intervening"] += 1
        elif not b or b.start-a.fifth > 8*S:
            flow["no_target"] += 1
        elif any(z.row in bad for z in [p, x, a, b] if z):
            flow["screen"] += 1
        else:
            flow["repeat" if x else "single"] += 1
            links = p.row, x.row if x else 0, a.row, b.row
            yield Probe(a.row, links, a.fifth-p.start, a.fifth-a.start,
                        p.split(), int(b.wearer and b.start-a.fifth <= 2*S),
                        min(2, i-prev-1))


def match(events, activity=False):
    singles = [z for z in events if not z.links[1]]
    for x in events:
        if not x.links[1]:
            continue
        ranked = []
        for y in singles:
            if activity and x.activity != y.activity:
                continue
            if (x.history == y.history and 2*max(x.age, y.age) <= 3*min(x.age, y.age)
                    and 4*max(x.span, y.span) <= 5*min(x.span, y.span)):
                cost = abs(log(x.age/y.age))+abs(log(x.span/y.span))
                ranked.append((cost, y.row, y))
        if ranked:
            y = min(ranked)[2]
            singles.remove(y)
            yield x, y


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("s01", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    calls, groups, conflicts = read(args.s01)
    bad, flow = excluded(groups, conflicts), Counter()
    probes, used = defaultdict(list), set()
    for rows in groups.values():
        if rows[0].tag in TAGS:
            probes[rows[0].tag].extend(candidates(rows, bad, flow))
    print(dict(flow))
    gains, null, all_pairs = {}, [], []
    for tag in TAGS:
        events = sorted(probes[tag], key=lambda x: (calls[x.row].start, x.row))
        pairs = dict(match(events))
        strict = dict(match(events, True))
        all_pairs.extend(pairs.items())
        shift = {x: y.hit for x, y in zip(events, events[1:]+events[:1])}
        clean = {}
        for x, y in pairs.items():
            linked = set(x.links+y.links)-{0}
            if len(linked) == 7 and used.isdisjoint(linked):
                clean[x] = y
                used.update(linked)
        def totals(m):
            return len(m), sum(x.hit for x in m), sum(y.hit for y in m.values())
        print(tag, "trials", len(events), "pairs", totals(pairs), "disjoint", totals(clean),
              "activity", totals(strict))
        if pairs:
            gains[tag] = mean(x.hit-y.hit for x, y in pairs.items())
            null.append(mean(shift[x]-shift[y] for x, y in pairs.items()))
        if args.rows:
            for x in events:
                print("row", tag, *x.links, x.hit, shift[x], pairs[x].row if x in pairs else 0,
                      int(x in clean), x.activity, strict[x].row if x in strict else 0, sep=",")
    summary(gains, null)
    for seconds in [1, 2, 4]:
        def prompt(x):
            b = calls[x.links[-1]]
            return int(b.wearer and b.start-calls[x.row].fifth <= seconds*S)
        hits = [(prompt(x), prompt(y)) for x, y in all_pairs]
        wins, losses = hits.count((1, 0)), hits.count((0, 1))
        n = wins+losses
        tail = sum(comb(n, j) for j in range(min(wins, losses)+1))/2**n
        print(seconds, "s", *map(sum, zip(*hits)), "wins losses", wins, losses,
              "two-sided sign reference", min(1, 2*tail))


if __name__ == "__main__":
    main()
