"""Other dates only. Frequency and alignment are separate tests."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
from hashlib import sha256
from itertools import accumulate
from math import comb, log
from pathlib import Path
import pickletools
from statistics import mean

S = 10_000_000
DEV = "106a 114b 119a 078a 085a 090a".split()
LATER = "091b 097a 100b 115b 133b 134a".split()
S01 = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
S05 = 'a5be2fc8c5f35efd3b5f815de7c9fcd4791e1e1e1e7eda8c116e399372f1e5b7'


@dataclass(frozen=True)
class Call:
    row: object
    rec: str
    tag: str
    start: int
    gaps: tuple
    role: str

    @property
    def end(self):
        return self.start+sum(self.gaps)


def ticks(v):
    return round(float(v)*S)


def verify(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Version mismatch: {path.name}")


def sources(args):
    import xlrd
    verify(args.s01, S01)
    verify(args.birth, S05)
    with args.s01.open(encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            rec = r["REC"]
            if rec[2:5] in {t[:3] for t in DEV+LATER}:
                g = tuple(ticks(r[f"ICI{k}"]) for k in range(1, int(r["nClicks"])))
                yield Call(i, rec, rec[2:6], ticks(r["TsTo"]), g, r["Whale"])
    # External row keys cannot coincide with the S01 flag integers.
    manifest = Path(__file__).with_name("inputs.sha256").read_text()
    for line in manifest.splitlines():
        digest, filename = line.split()
        if not filename.startswith("S04/"):
            continue
        file = args.may/Path(filename).name
        verify(file, digest)
        ws = xlrd.open_workbook(str(file)).sheet_by_index(0)
        if (file.stem in {"sw140b_Coda_27", "sw143a_Coda_8"}
                or not set(ws.col_values(1)[1:]) <= {0, 1}):
            continue
        day = "20180523" if file.stem.startswith("sw143") else "20180520"
        for j in range(1, ws.nrows):
            times = [ticks(z) for z in ws.row_values(j)[4:] if z != ""]
            if not times:
                continue
            g = tuple(b-a for a, b in zip(times, times[1:]))
            if min(g, default=1) <= 0:
                raise ValueError((file.name, j+1))
            yield Call(f"{file.stem}:{j+1:05}", file.stem, day, times[0], g, str(int(ws.cell_value(j, 1))))
    with args.birth.open(encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            gaps = tuple(ticks(r[f"ICI{k}"]) for k in range(1, 40)
                         if float(r[f"ICI{k}"] or 0) > 0)
            yield Call(f"S05:{i:05}", r["Recording"], "20230708", ticks(r["TfS"]),
                       gaps, r["SegmentWhale"])


def screen(rows):
    marks = sorted((t, x.row) for x in rows for t in accumulate(x.gaps, initial=x.start))
    times = [t for t, _ in marks]
    bad = set()
    for x in rows:
        lo, hi = bisect_left(times, x.start-S//100), bisect_right(times, x.start+S//100)
        if any(i != x.row for _, i in marks[lo:hi]):
            bad.add(x.row)
    return bad


# Pinned label reader, trial clock and one-to-one match from T-125.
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
        return self.base.row if self.base else 0, self.cue.row, self.target.row

    def delay(self, shift):
        return self.target.start-self.cue.start-self.span-shift

    def hit(self, shift, seconds):
        other = self.target.role != self.cue.role
        return int(other and S//100 < self.delay(shift) <= seconds*S)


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


def eligible(rows, banned, flags, known, audit):
    bad = banned | screen(rows)
    past, last_end = {}, -10**18
    for i, (a, b) in enumerate(zip(rows, rows[1:])):
        active = last_end >= a.start
        last_end = max(last_end, a.end)
        k = past.get(a.role)
        past[a.role] = i
        if audit:
            if a.row not in flags or active or not a.gaps or bad.intersection((a.row, b.row)):
                continue
            history = [z for z in rows[:i] if z.role == b.role and a.start-z.start <= 30*S]
            pace = None
            if len(history) >= 2:
                u, v = history[-2:]
                pace = 2*v.start-u.start-(a.end-a.gaps[-1])
            yield Trial(None, a, b, False, sum(a.gaps[:-1]), a.gaps[-1]), pace
            continue
        if k is None or active:
            continue
        p = rows[k]
        if bad.intersection((p.row, a.row, b.row)) or a.start-p.start > 15*S:
            continue
        n = len(p.gaps)
        if n < 2 or p.row in flags:
            continue
        extra = len(a.gaps)-n
        if extra not in (0, 1) or (known and extra != int(a.row in flags)):
            continue
        if any(4*max(x, y) > 5*min(x, y) for x, y in zip(p.gaps, a.gaps)):
            continue
        trial = Trial(p, a, b, i-k > 1, sum(a.gaps[:n]), a.gaps[-1] if extra else 0)
        history = [z for z in rows[:i] if z.role == b.role and a.start-z.start <= 30*S]
        pace = None
        if len(history) >= 2:
            u, v = history[-2:]
            pace = 2*v.start-u.start-(a.start+trial.span)
        yield trial, pace


def influence(values):
    if values:
        out = {k: mean(v for j, v in values.items() if j != k) for k in values if len(values)>1}
        print("date mean", mean(values.values()), "deletions",
              (min(out.values()), max(out.values())) if out else "NA")


def report(label, days, bins, detail):
    tests, periods = [], []
    clean, results, deltas = set(), [], {}
    clocks, tempo = {}, {}
    for d in days:
        items = bins[d]
        forecast, onsets, pairs, seen = [], [], [], set()
        # Keep S01 matching within tag as in #125. No cross-file transfer for S04/S05.
        matched_by = defaultdict(list)
        for x, pace in items:
            a = x.cue
            if (x.lag and x.target.role != a.role and S//100 < x.delay(0) <= 2*S):
                onsets.append((x, pace))
            if x.base and (not x.lag or S//100 < x.delay(x.lag) <= 8*S):
                if x.delay(x.lag) > S//100:
                    matched_by[d if d in DEV+LATER else a.rec].append(x)
        for group in matched_by.values():
            group.sort(key=lambda x: (x.cue.start, x.cue.row))
            for x, y in matched(group):
                keys = set(x.rows+y.rows)
                keep = int(clean.isdisjoint(keys))
                if keep:
                    clean.update(keys)
                hits = tuple(z.hit(x.lag, sec) for sec in [2, 4] for z in (x, y))
                results.append((*hits, keep))
                pairs.append(hits)
                seen.add(x)
                if detail:
                    print("pair", label, d, *x.rows, *y.rows, *hits, keep, sep=",")
        if pairs:
            deltas[d] = mean(a-b for a, b, _, _ in pairs)
        if detail and label != "audit":
            for x, _ in items:
                if x.lag and x not in seen:
                    print("unpaired", label, d, *x.rows, sep=",")
        onsets.sort(key=lambda t: (t[0].cue.rec, t[0].cue.start, t[0].cue.row))
        own = []
        for (x, pace), (other, _) in zip(onsets, onsets[1:]+onsets[:1]):
            target = x.delay(0)
            margin = target-x.lag
            timing = "before" if margin < -S//100 else ("after" if margin > S//100 else "tie")
            errors = tuple(abs(target-clock) for clock in
                           [2974121, x.lag+1241500, other.lag+1241500])
            forecast.append((*errors, timing))
            schedule = abs(target-pace) if pace is not None else None
            if schedule is not None:
                own.append((schedule, errors[1]))
            if detail:
                print("clock", label, d, *x.rows, timing, *errors,
                      schedule if schedule is not None else "NA", sep=",")
        tests.extend(forecast)
        periods.extend(own)
        if forecast:
            clocks[d] = mean((u-v)/S for u, v, _, _ in forecast)
        if own:
            tempo[d] = mean((u-v)/S for u, v in own)
        print(d, "extra", sum(x.lag > 0 for x, _ in items), "pairs", len(pairs),
              *map(sum, zip(*pairs)), "order", dict(Counter(f[-1] for f in forecast)),
              "own", len(own))
    for k in ([] if label == "audit" else [0, 2]):
        diffs = Counter(r[k]-r[k+1] for r in results)
        n = diffs[1]+diffs[-1]
        sign = min(1, 2*sum(comb(n, j) for j in range(min(diffs[1], diffs[-1])+1))/2**n)
        print(label, k+2, "seconds", len(results), sum(r[k] for r in results),
              sum(r[k+1] for r in results), "discordances", n, "p", sign if n else "NA",
              "disjoint", sum(r[-1] for r in results),
              *[sum(r[j]*r[-1] for r in results) for j in [k, k+1]])
    if label != "audit":
        print(label, "paired differences", deltas)
        influence(deltas)
    for title, subset in [("all", tests), ("after", [z for z in tests if z[-1] == "after"])]:
        print(label, title, len(subset), "mean absolute ms, base extra rotated",
              *[mean(v[j] for v in subset)/10000 for j in range(3) if subset])
    print(label, "common", len(periods), "own extra ms",
          *[mean(v[j] for v in periods)/10000 for j in range(2) if periods])
    print(label, "base minus extra", clocks)
    influence(clocks)
    print(label, "own minus extra", tempo)
    influence(tempo)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ["s01", "ornaments", "may", "birth"]:
        p.add_argument(key, type=Path)
    p.add_argument("--rows", action="store_true")
    p.add_argument("--labels-only", action="store_true")
    args = p.parse_args()
    flags = labels(args.ornaments)
    groups, bins = defaultdict(list), defaultdict(list)
    wearers = []
    for a in sources(args):
        groups[a.tag, a.rec].append(a)
        if a.role == "1" and isinstance(a.row, int):
            wearers.append(a)
    conflicts = {a.row for a in wearers for b in wearers
                 if a.tag[:3] == b.tag[:3] and a.tag != b.tag
                 and len(a.gaps) == len(b.gaps)
                 and all(abs(x-y) < S//500 for x, y in zip(a.gaps, b.gaps))}
    days = DEV+LATER
    external = ["20180520", "20180523", "20230708"]
    for (tag, rec), rows in groups.items():
        if tag not in days+external or (args.labels_only and tag in external):
            continue
        rows.sort(key=lambda c: (c.start, c.row))
        bins[tag].extend(eligible(rows, conflicts, flags, tag in days, args.labels_only))
    if args.labels_only:
        report("audit", days, bins, args.rows)
        return
    for name, subset in [("development", DEV), ("later", LATER), ("proxy", external)]:
        print(name, "input", sum(len(v) for (d, _), v in groups.items() if d in subset))
        report(name, subset, bins, args.rows)


if __name__ == "__main__":
    main()
