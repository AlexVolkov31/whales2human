"""Compare gap shape with span at click four, holding out dates or years."""
import argparse
import csv
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from statistics import mean, median

import numpy as np

TAGS = "106a 114b 119a 061b 078a 085a 090a".split()
S = 10_000_000
HASH = ["1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2",
        "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf"]
K = 11


def collect(path, pacific):
    if sha256(path.read_bytes()).hexdigest() != HASH[pacific]:
        raise ValueError("Check archive version")
    pools, flow = defaultdict(list), Counter()
    with path.open(encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            if pacific:
                fold, clan = r["year"], r["clan_name"]
                if not clan or clan == "#N/A":
                    flow["unassigned"] += 1
                    continue
                if not r["date"].startswith(fold):
                    flow["conflicting_year"] += 1
                    print("Conflicting year at CSV row", i)
                    continue
            else:
                fold, clan = r["REC"][2:6], "Dominica"
                if fold not in TAGS:
                    flow["other_tag_or_date"] += 1
                    continue
            gaps = []
            for j in range(1, 31 if pacific else 29):
                x = round(float(r[f"ICI{j}"] or 0)*S)
                if x <= 0:
                    break
                gaps.append(x)
            if len(gaps) < 3:
                flow["short"] += 1
                continue
            a, b, c = gaps[:3]
            gate = "out"
            if min(a, b) >= 2200000 and 150000 <= c < 1600000:
                gate = "sharp" if 6*c < a+b else "mild"
            pools[clan, gate].append((i, fold, a, b, c, len(gaps)+1,
                                      gaps[3] if len(gaps) > 3 else 0))
    return pools, flow


def vote(indices, outcomes):
    n = min(Counter(outcomes[j][0] for j in indices).items(),
            key=lambda item: (-item[1], item[0]))[0]
    gap = median(outcomes[j][1] for j in indices if outcomes[j][0] == n)
    return n, gap


def hits(guess, truth):
    n, x = guess
    m, y = truth
    return int(n == m and 20*max(x, y) <= 23*min(x, y))


def score(rows, flow):
    raw = np.array([r[2:5] for r in rows], dtype=np.int64)
    shape = np.log(raw.astype(float))
    span = np.log(raw.sum(axis=1).astype(float))
    folds = np.array([r[1] for r in rows])
    outcomes = [r[5:] for r in rows]
    for j, (i, fold, *_) in enumerate(rows):
        train = np.flatnonzero((folds != fold) & np.any(raw != raw[j], axis=1))
        if len(train) < K:
            flow["few"] += 1
            continue
        diff = shape[train]-shape[j]
        # Stable sort breaks exact distance ties by CSV row, including span ties.
        near = np.argsort(np.sum(diff*diff, axis=1), kind="stable")[:K]
        coarse = np.argsort(abs(span[train]-span[j]), kind="stable")[:K]
        votes = [vote(train[k], outcomes)
                 for k in [near, coarse, (near+1) % len(train)]]
        truth = outcomes[j]
        joint = tuple(hits(v, truth) for v in votes)
        counts = tuple(int(v[0] == truth[0]) for v in votes[:2])
        flow["scored"] += 1
        yield fold, i, truth, votes, joint+counts+(int(truth[0] > 4),)


def run(path, pacific, detail):
    pools, flow = collect(path, pacific)
    label = "S02" if pacific else "S01"
    groups = defaultdict(list)
    for (_, gate), rows in pools.items():
        for fold, i, truth, votes, scores in score(rows, flow):
            groups[fold].append(scores)
            if detail:
                print("row", label, fold, i, gate, *truth,
                      *(v for pair in votes for v in pair), *scores[:5], sep=",")
    print(label, dict(flow), "shape span rotated countShape countSpan continue")
    diffs, decoys, all_rows = {}, [], []
    for fold, v in sorted(groups.items()):
        sums = [sum(t) for t in zip(*v)]
        print(fold, len(v), *sums)
        all_rows.extend(v)
        diffs[fold] = (sums[0]-sums[1])/len(v)
        decoys.append((sums[0]-sums[2])/len(v))
    if len(diffs) > 1:
        drops = {k: mean(x for j, x in diffs.items() if j != k) for k in diffs}
        print(label, "total", len(all_rows), *map(sum, zip(*all_rows)))
        print(label, "continuing", *map(sum, zip(*(v for v in all_rows if v[-1]))))
        print(label, "gain", mean(diffs.values()), "vs decoy", mean(decoys),
              "drop range", min(drops.values()), max(drops.values()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dialogues", type=Path)
    parser.add_argument("pacific", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    run(args.dialogues, False, args.rows)
    run(args.pacific, True, args.rows)
