"""Score only the other tag against the credited side's initial depth."""
import numpy as np
from scipy.io import loadmat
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

def ledger(path, calls):
    digest = "c8390504c47f13911dbff2ccbed4328e0d79ae7a0a780b981805d02fdcc94945"
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("Use T-66 at 908d0ed with LF endings")
    with path.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            yield r["status"], calls[int(r["left"])], calls[int(r["right"])]


def sensor(path, tag):
    flags = {"078a": 35600, "090b": 32485, "119a": 33470, "119b": 31620}
    name = ("sw14_" if tag.startswith("1") else "sw15_")+tag+"prh10.mat"
    manifest = Path(__file__).with_name("inputs.sha256").read_text().splitlines()
    hashes = {name.split("/")[-1]: digest for digest, name in map(str.split, manifest)}
    f = path/name
    if sha256(f.read_bytes()).hexdigest() != hashes[name]:
        raise ValueError(name)
    data = loadmat(f, squeeze_me=True, variable_names=["fs", "p"])
    if data["fs"] != 10:
        raise ValueError("Expected 10 Hz")
    limit = 10*(flags[tag]-30) if tag in flags else None
    return np.array(data["p"][:limit], dtype=float)


def tick(x):
    return x.fifth//(S//10)


def measure(a, b, data, shift=0):
    # a is the candidate caller. b is the only forecast target.
    samples = []
    for x in (a, b):
        j = tick(x)+10*shift
        v = data[x.tag]
        if j < 54 or j+50 >= len(v) or not np.isfinite(v[j-54:j+51]).all():
            return "coverage"
        samples.append([float(np.median(v[t-4:t+1])) for t in [j-50, j, j+50]])
    target = samples[0][1]
    prev, start, later = samples[1]
    if abs(target-start) < 2:
        return "level"
    base = max(0, 2*start-prev)
    direction = 1 if target > start else -1
    cue = base+direction*max(0, min(.5, direction*(target-base)))
    new = abs(start-prev) < .5 and direction*(later-start) >= .5
    residual = direction*(later-base)
    return (abs(base-later), abs(cue-later), int(abs(start-prev) < .5), int(new),
            int(residual > 0)-int(residual < 0))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("s01", type=Path)
    p.add_argument("ledger", type=Path)
    p.add_argument("directory", type=Path)
    p.add_argument("--rows", action="store_true")
    args = p.parse_args()
    calls, groups, conflicts = read(args.s01)
    pairs = sorted(ledger(args.ledger, calls), key=lambda r: (r[1].start, r[1].row))
    flow, data, used, byday = Counter(), {}, defaultdict(list), defaultdict(list)
    for status, l, r in pairs:
        if status not in {"left", "right"}:
            continue
        a, b = (l, r) if status == "left" else (r, l)
        if not (a.split() and b.split()):
            flow["shape"] += 1
            continue
        if a.row in conflicts:
            flow["disputed"] += 1
            continue
        if any(u != x and x.start <= u.start <= x.fifth
               for x in (l, r) for u in groups[x.rec]):
            flow["busy"] += 1
            continue
        for x in (l, r):
            if x.tag not in data:
                data[x.tag] = sensor(args.directory, x.tag)
        result = measure(a, b, data)
        if isinstance(result, str):
            flow[result] += 1
            continue
        if any(abs(tick(x)-k) <= 100 for x in (l, r) for k in used[x.tag]):
            flow["overlap"] += 1
            continue
        for x in (l, r):
            used[x.tag].append(tick(x))
        alt = measure(a, b, data, -30)
        if isinstance(alt, str):
            flow["shift_"+alt] += 1
            alt = None
        byday[a.tag[:3]].append((result, alt))
        flow["scored"] += 1
        if args.rows:
            print("row", a.tag[:3], a.row, b.row, *result,
                  *(alt[:2] if alt else ("NA", "NA")), sep=",")
    print(dict(flow))
    gain, common = {}, []
    for d, rows in sorted(byday.items()):
        main_rows = [x for x, _ in rows]
        gains = [x[0]-x[1] for x in main_rows]
        gain[d] = mean(gains)
        common.extend((x[0]-x[1], y[0]-y[1]) for x, y in rows if y)
        print(d, len(rows), "mean errors", *map(mean, list(zip(*main_rows))[:2]),
              "prior steady / toward", sum(x[2] for x in main_rows), sum(x[3] for x in main_rows),
              "residual signs", dict(Counter(x[4] for x in main_rows)))
    if gain:
        print("date gains", gain, "mean", mean(gain.values()))
    if len(gain) > 1:
        print("drop", {d: mean(v for t, v in gain.items() if t != d) for d in gain})
    print("common", len(common), "real and shifted gain", *map(mean, zip(*common)))


if __name__ == "__main__":
    main()
