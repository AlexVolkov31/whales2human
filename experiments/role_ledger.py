"""T-66. Reconstruct links and flag ambiguous role assignments. Standard library."""
import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
from itertools import accumulate, combinations
from pathlib import Path
from statistics import median

DAYS = "106 114 119 061 078 085 090".split()
HASH = ["1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2",
        "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"]
S = 10_000_000


@dataclass
class Call:
    tag: str
    rec: str
    start: int
    gaps: tuple
    focal: str


def read(path, second):
    if sha256(path.read_bytes()).hexdigest() != HASH[second]:
        raise ValueError("Unexpected source bytes")
    calls = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            tag = r["Tag"] if second else r["REC"][:6]
            if tag[2:5] not in DAYS:
                continue
            if second and int(r["nClicks"]) > 41:
                print("Unrepresentable retagged row (S01 maximum is 29)", i)
                continue
            gaps = tuple(round(float(r[f"ICI{j}"])*S) for j in range(1, int(r["nClicks"])))
            flag = {"1.0": "1", "0.0": "0"}.get(r.get("Focal"), "?")
            if not second:
                flag = str(int(r["Whale"] == "1"))
            calls[i] = Call(tag, r["REC"], round(float(r["TsTo"])*S), gaps, flag)
    return calls


def near(a, b, eps):
    return len(a.gaps) == len(b.gaps) and all(abs(u-v) <= eps for u, v in zip(a.gaps, b.gaps))


def unique(edges):
    left = Counter(i for i, j in edges)
    right = Counter(j for i, j in edges)
    return [(i, j) for i, j in edges if left[i] == right[j] == 1]


def crosswalk(calls, retag, eps, detail):
    groups, marks, other = defaultdict(list), defaultdict(list), defaultdict(list)
    for i, c in calls.items():
        groups[c.tag].append(i)
        marks[c.rec].extend((t, i) for t in accumulate(c.gaps, initial=c.start))
    for j, d in retag.items():
        other[d.tag].append(j)
    match = dict(unique([(i, j) for i, c in calls.items() for j in other[c.tag]
                         if abs(c.start-retag[j].start) <= S//100 and near(c, retag[j], eps)]))
    flags = {i: retag[match[i]].focal if i in match else "?" for i in calls}
    changed = {i for i in calls if flags[i] not in ("?", calls[i].focal)}
    print("Join", len(match), "unresolved", list(flags.values()).count("?"), "changed", len(changed))
    bad = {i for i, c in calls.items()
           if any(j != i and abs(t-c.start) <= S//100 for t, j in marks[c.rec])}
    edges = []
    for a, b in combinations(sorted(groups), 2):
        if a[:5] != b[:5]:
            continue
        offsets = {(i, j): calls[j].start-calls[i].start
                   for i in groups[a] if len(calls[i].gaps) >= 3
                   for j in groups[b] if near(calls[i], calls[j], eps)}
        if not offsets:
            print(a, b, "no links")
            continue
        def around(x):
            return [p for p in offsets if abs(offsets[p]-x) <= S//2]
        seed = max(sorted(set(offsets.values())), key=lambda x: len(around(x)))
        center = median(offsets[p] for p in around(seed))
        linked = unique(around(center))
        decoy = [len(unique(around(center+k*S))) for k in range(-50, 51, 5) if k]
        clean = [(i, j) for i, j in linked if i not in bad and j not in bad]
        print(a, b, "offset_s", round(center/S, 6), "mutual/clean", len(linked), len(clean),
              "shift sum/max", sum(decoy), max(decoy))
        if len(linked) >= 3 and len(linked) > max(decoy):
            edges.extend(clean)
    degree = Counter(k for edge in edges for k in edge)
    table, flow, byday, doubles = [], Counter(), defaultdict(Counter), set()
    for i, j in sorted(edges):
        orig = calls[i].focal + calls[j].focal
        new = flags[i]+flags[j]
        day = calls[i].tag[2:5]
        if max(degree[i], degree[j]) > 1:
            state = "multi"
        else:
            if orig == "11":
                doubles.update((i, j))
                byday[day][new] += 1
            if "?" in new:
                state = "missing"
            elif orig != new:
                state = "changed"
            else:
                state = {"10": "left", "01": "right", "00": "neither", "11": "both"}[orig]
        flow[state] += 1
        table.append([i, j, match.get(i, ""), match.get(j, ""), orig, new, state])
    print("Disposition", dict(flow), "double histories", {d: dict(c) for d, c in byday.items()})
    if byday:
        largest = min(byday, key=lambda d: (-byday[d].total(), DAYS.index(d)))
        for drop in (None, largest):
            sample = sum((c for d, c in byday.items() if d != drop), Counter())
            print("Omit", drop, "single after retagging", sample["10"]+sample["01"], "/", sample.total())
    if detail:
        with detail.open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["left", "right", "re_left", "re_right", "original", "retagged", "status"])
            w.writerows(table)
    return doubles, changed, {i for i in calls if flags[i] == "?"}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("s01", "retagged"):
        p.add_argument(name, type=Path)
    p.add_argument("--rows", nargs="?", const=Path("pairs.csv"), type=Path)
    p.add_argument("--audits", nargs=2, type=Path)
    args = p.parse_args()
    calls, retag = read(args.s01, False), read(args.retagged, True)
    print("Rows", len(calls), len(retag), "S01 clicks", sum(1+len(c.gaps) for c in calls.values()))
    for eps in [10000, 5000]:
        print("Tolerance ms", eps/10000)
        flags = crosswalk(calls, retag, eps, args.rows if eps == 10000 else None)
        if args.audits:
            for label, path, n in zip((23, 47), args.audits, (4, 3)):
                sets = [set(map(int, r[:n])) for r in csv.reader(path.read_text().splitlines())
                        if len(r) >= n and r[0].isdigit()]
                print("PR", label, len(sets), "trials touching double / changed / unresolved",
                      [sum(bool(s & group) for s in sets) for group in flags])


if __name__ == "__main__":
    main()
