"""At the extra click on a repeat, compare the next start with a lag-matched plain repeat."""
from itertools import accumulate
from math import comb, log
import pickletools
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


def labels(path):
    data = path.read_bytes()
    if sha256(data).hexdigest() != "8e37ba3e6ee9938286cc255be0a5fd07067fd8aa4b0393c8978e9968c1655f1d":
        raise ValueError("Unexpected ornament table")
    # Inspect only the pinned flat binary sequence. No deserialization.
    yes, n = set(), 0
    for op, v, _ in pickletools.genops(data):
        if op.name == "BININT1" and v in (0, 1):
            if v:
                yes.add(n+2)
            n += 1
        elif op.name not in {"PROTO", "EMPTY_LIST", "BINPUT", "MARK", "APPENDS", "STOP"}:
            raise ValueError(op.name)
    if (n, len(yes)) != (3840, 151):
        raise ValueError("Expected the published row order")
    return yes


@dataclass(frozen=True)
class Trial:
    base: Call
    cue: Call
    target: Call
    intervening: bool
    span: int
    lag: int

    @property
    def rows(self):
        return self.base.row, self.cue.row, self.target.row

    def delay(self, shift):
        return self.target.start-self.cue.start-self.span-shift

    def hit(self, shift, seconds, direct):
        other = self.target.wearer if direct else self.target.role != self.cue.role
        return int(other and S//100 < self.delay(shift) <= seconds*S)


def extract(rows, direct, bad, yes, flow, audit):
    for i, a in enumerate(rows):
        b = rows[i+1] if i+1 < len(rows) else None
        if direct:
            if a.wearer or not a.split() or not b or not a.fifth < b.start <= a.fifth+8*S:
                continue
            j = next((m for m in range(i-1, -1, -1) if rows[m].wearer), None)
            if j is None or a.start-rows[j].start > 15*S or rows[j].row in bad:
                continue
            k = next((m for m in range(i-1, j, -1)
                      if rows[m].role == a.role and rows[m].split()), None)
        else:
            k = next((m for m in range(i-1, -1, -1) if rows[m].role == a.role), None)
        if k is None or a.start-rows[k].start > 15*S:
            continue
        p = rows[k]
        if not b or bad.intersection((p.row, a.row, b.row)) or any(z.end >= a.start for z in rows[:i]):
            continue
        flagged = a.row in yes
        if direct:
            audit.append((p.row, a.row, b.row, int(flagged),
                          int(b.wearer and b.start-a.fifth <= 2*S),
                          int(b.wearer and b.start-a.fifth <= 4*S),
                          int(flagged and b.start <= a.end+S//100)))
        n = len(p.gaps)
        if p.row in yes or n < 2 or (direct and n != 4):
            flow["base"] += 1
        elif len(a.gaps) != n+int(flagged):
            flow["length"] += 1
        elif any(4*max(x, y) > 5*min(x, y) for x, y in zip(p.gaps, a.gaps)):
            flow["shape"] += 1
        else:
            trial = Trial(p, a, b, i-k > 1, sum(a.gaps[:n]), a.gaps[-1] if flagged else 0)
            if trial.delay(trial.lag) <= S//100:
                flow["early_extra" if flagged else "early_plain"] += 1
            elif trial.delay(trial.lag) > 8*S and flagged:
                flow["late_extra"] += 1
            else:
                flow["extra" if flagged else "plain_pool"] += 1
                yield trial


def options_for(x, controls, lag):
    for y in controls:
        if (x.cue.role != y.cue.role or x.intervening != y.intervening
                or len(x.base.gaps) != len(y.base.gaps) or set(x.rows).intersection(y.rows)
                or not S//100 < y.delay(lag) <= 8*S):
            continue
        f, g = x.span, y.span
        u, v = x.cue.start-x.base.start, y.cue.start-y.base.start
        if 4*max(f, g) <= 5*min(f, g) and max(u, v) <= 2*min(u, v):
            yield abs(log(f/g))+abs(log(u/v)), y.cue.row, y


def matched(events):
    controls = [x for x in events if not x.lag]
    for x in events:
        if not x.lag:
            continue
        options = list(options_for(x, controls, x.lag))
        if options:
            y = min(options)[2]
            controls.remove(y)
            yield x, y


def challenge(events, pairs, detail):
    plain = [x for x in events if not x.lag]
    for local in (False, True):
        for base in (False, True):
            scores, distinct, gained = [], set(), 0
            for x in pairs:
                lag = 0 if base else x.lag
                peers = [y for _, _, y in options_for(x, plain, lag)
                         if not local or x.cue.rec == y.cue.rec]
                if not peers or not S//100 < x.delay(lag) <= 8*S:
                    continue
                scores.append((x.hit(lag, 2, False), mean(y.hit(lag, 2, False) for y in peers)))
                distinct.update(y.cue.row for y in peers)
                gained += int(any(y.delay(x.lag) <= S//100 for y in peers))
                if detail:
                    print("peer", int(local), int(base), x.cue.row,
                          *(f"{y.cue.row}:{y.hit(lag, 2, False)}" for y in peers), sep=",")
            print("challenge", events[0].cue.tag, "local", local, "base", base,
                  "cases", len(scores), "observed/expected", *map(sum, zip(*scores)),
                  "unique", len(distinct), "gained", gained)


def report(groups, bad, yes, direct, detail):
    flow, audit, bins = Counter(), [], defaultdict(list)
    for group in groups.values():
        if group[0].tag in TAGS:
            bins[group[0].tag].extend(extract(group, direct, bad, yes, flow, audit))
    name = "direct" if direct else "broad"
    print(name, "flow", dict(flow))
    if direct:
        for flag in [0, 1]:
            subset = [r for r in audit if r[3] == flag]
            print("audit", flag, len(subset), "2s 4s early", *map(sum, zip(*(r[4:] for r in subset))))
        if detail:
            for r in audit:
                print("auditrow", *r, sep=",")
    used, scores = set(), []
    for tag in TAGS:
        events = sorted(bins[tag], key=lambda x: (x.cue.start, x.cue.row))
        pairs = dict(matched(events))
        if pairs and not direct:
            challenge(events, pairs, detail)
        for x in events:
            if not x.lag:
                continue
            if x not in pairs:
                if detail:
                    print("unmatched", name, tag, *x.rows, sep=",")
                continue
            y = pairs[x]
            keys = set(x.rows+y.rows)
            keep = int(used.isdisjoint(keys))
            if keep:
                used.update(keys)
            values = [z.hit(x.lag, s, direct) for s in [2, 4] for z in [x, y]]
            scores.append((tag, keep, *values))
            if detail:
                print("pair", name, tag, *x.rows, *y.rows, keep, *values, sep=",")
    for k in (2, 4):
        dates = defaultdict(list)
        subset = []
        for row in scores:
            a, b = row[k:k+2]
            dates[row[0]].append(a-b)
            if row[1]:
                subset.append((a, b))
        delta = {d: mean(v) for d, v in dates.items()}
        diff = Counter(x for values in dates.values() for x in values)
        n = diff[1]+diff[-1]
        p = min(1, 2*sum(comb(n, h) for h in range(min(diff[1], diff[-1])+1))/2**n)
        print(name, k, "pairs", len(scores), sum(r[k] for r in scores), sum(r[k+1] for r in scores),
              "disjoint", len(subset), *map(sum, zip(*subset)), "discordant", n, "sign", p if n else "NA")
        if dates:
            print("dates", delta, "mean", mean(delta.values()), "delete",
                  {d: mean(y for t, y in delta.items() if t != d) for d in delta if len(delta) > 1})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("s01", type=Path)
    parser.add_argument("ornaments", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    _, groups, conflicts = read(args.s01)
    bad = excluded(groups, conflicts)
    yes = labels(args.ornaments)
    for direct in (True, False):
        report(groups, bad, yes, direct, args.rows)
