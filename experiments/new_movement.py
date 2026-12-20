"""T01. Separate new departures and sustained heading changes from motion in progress."""
import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
from itertools import accumulate
from pathlib import Path
from statistics import mean

import numpy as np
from scipy.io import loadmat
from scipy.ndimage import median_filter

S01 = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
RETAG = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
LEDGER = "c8390504c47f13911dbff2ccbed4328e0d79ae7a0a780b981805d02fdcc94945"
EXTRA = "5a6a8e10032a2e332dacbd10a29df5ffca0023308f6287500fb1381a1717171d"
DAYS = "106a 114b 119a 061b 078a 085a 090a".split()
STOP = dict(zip("061b 078a 085a 090b 106a 106b 114b 119a 119b".split(),
                (26830, 35600, 34260, 32485, 30655, 32175, 23390, 33470, 31620)))


def checked(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Unexpected input: {path.name}")
    return path


def read(path, digest, extra=False):
    calls = {}
    with checked(path, digest).open(encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            tag = r["REC"][2:6]
            if (tag == "103a") if extra else (tag[:3] in {t[:3] for t in DAYS}):
                n = int(r["nClicks"])
                # The retagged table stops at ICI40. Retain earlier marks for screening.
                gaps = tuple(float(r[f"ICI{k}"]) for k in range(1, min(41, n)))
                nonfocal = r["Focal"] == "0.0" if "Focal" in r else r["Whale"] != "1"
                calls[i] = (tag, r["REC"], float(r["TsTo"]), gaps, nonfocal)
    return calls


def cues(calls, retag, indices):
    marks, lookup, counts = defaultdict(list), defaultdict(list), Counter()
    for i, (_, rec, s, g, _) in calls.items():
        marks[rec].extend((i, t) for t in accumulate(g, initial=s))
    for tag, _, s, g, nonfocal in retag.values():
        lookup[tag].append((s, g, nonfocal))
    valid = defaultdict(list)
    for i in indices:
        tag, rec, s, g, other = calls[i]
        if not other:
            counts["not nonfocal"] += 1
            continue
        if len(g) < 4 or min(g[:4]) <= 0:
            counts["short"] += 1
            continue
        if retag:
            matches = [other2 for t, h, other2 in lookup[tag]
                       if abs(t-s) <= .01000001 and len(g) == len(h)
                       and all(abs(a-b) <= .00100001 for a, b in zip(g, h))]
            if matches != [True]:
                counts["missing or conflicting"] += 1
                continue
        if any(j != i and abs(t-u) <= .01000001 for j, u in marks[rec]
               for t in accumulate(g[:4], initial=s)):
            counts["competition"] += 1
            continue
        span = sum(g[:4])
        valid[tag].append((s+span, s, i, int(span < .5-1e-9)))
    print("Input rows", len(indices), dict(counts), "cues", sum(map(len, valid.values())))
    return valid


def sensors(root, tag, hashes):
    year = "16" if tag == "103a" else ("14" if tag[0] == "1" else "15")
    name = f"sw{year}_{tag}prh10.mat"
    path = checked(root/name, EXTRA if year == "16" else hashes[name])
    d = loadmat(path, squeeze_me=True, variable_names=["fs", "p", "pitch", "head"])
    if d["fs"] != 10:
        raise ValueError(name)
    end = 10*(STOP[tag]-30) if tag in STOP else None
    p, pitch, head = [np.asarray(d[key][:end], float) for key in ("p", "pitch", "head")]
    p[0] = p[1]
    depth = np.roll(median_filter(p, size=5, mode="nearest"), 2)
    depth[:4] = np.nan
    return np.array([depth, np.degrees(pitch), np.degrees(head)])


def angular(x, y):
    return abs((x-y+180) % 360-180)


@dataclass
class Event:
    row: int
    tag: str
    t: float
    fast: int
    y: int
    x: np.ndarray


def classify(tag, data, tasks, mode, losses):
    depth, pitch, head = data
    last = -1
    duration = 700 if mode == "dive" else 100
    for t, s, row, fast in sorted(tasks):
        i, j = int(10*s+1e-8), int(10*t+1e-8)
        a, b = i-50, j+duration
        if a < 4 or j <= i or b >= len(head) or not np.isfinite(data[:, a:b+1]).all():
            losses["coverage"] += 1
            continue
        speed = (depth[i]-depth[a])/5
        prior = angular(head[i], head[a])
        if mode == "dive":
            # Index k denotes the first sample at or below 30 m. Require the next 100 as well.
            y = int(any(depth[k:k+101].min() >= 20 for k in
                        np.flatnonzero(depth[j+1:j+601] >= 30)+j+1))
            if depth[j] > 10:
                losses["deep"] += 1
                continue
            if (speed > .3 or (depth[j]-depth[i])*10/(j-i) > .3
                    or min(pitch[i], pitch[j]) < -5):
                losses["already moving or tilted"] += 1
                losses["departures among those"] += y
                continue
        else:
            if abs(pitch[a:b+1]).max() >= 60:
                losses["steep"] += 1
                continue
            if angular(head[a:j+1], head[j]).max() > 10:
                losses["unsteady beforehand"] += 1
                continue
            turned = angular(head[j+1:b+1], head[j]) >= 30
            y = int(np.convolve(turned.astype(int), np.ones(20), "valid").max() == 20)
        if s <= last:
            losses["overlap"] += 1
            continue
        last = t+duration/10
        yield Event(row, tag, t, fast, y,
                    np.array([depth[j]/10, speed/.3, pitch[j]/10, prior/10, t/600]))


def report(sample, mode, groups, detail):
    scores, null, sizes = {}, {}, {}
    print(sample, mode, "row,tag,fast,outcome,matched_slow")
    for tag, events in sorted(groups.items()):
        if not events:
            continue
        slow = {k for k, e in enumerate(events) if not e.fast}
        pairs = {}
        for k, e in enumerate(events):
            if not e.fast:
                continue
            options = []
            for h in slow:
                delta = abs(events[h].x-e.x)
                if max(delta[:4]) <= 1 and delta[4] <= 3:
                    options.append((delta@delta, events[h].row, h))
            if options:
                h = min(options)[2]
                pairs[k] = h
                slow.remove(h)
        if detail:
            for k, e in enumerate(events):
                control = events[pairs[k]].row if k in pairs else "-"
                print(sample, mode, e.row, tag, e.fast, e.y, control, sep=",")
        n = len(events)
        y = [e.y for e in events]
        f = [e.y for e in events if e.fast]
        pos = sum(y[k] for k in pairs), sum(y[h] for h in pairs.values())
        print(tag, "fast", sum(f), len(f), "slow", sum(y)-sum(f), n-len(f),
              "pairs", len(pairs), "events", *pos)
        if pairs:
            day = tag[:3]
            sizes[day] = sizes.get(day, 0)+len(pairs)
            scores[day] = scores.get(day, 0)+pos[0]-pos[1]
            # Over all non-identity circular shifts each index sees every other label once.
            null[day] = null.get(day, 0)+(pos[1]-pos[0])/(n-1)
    if sizes:
        large = min(sizes, key=lambda d: (-sizes[d], (DAYS+["103a"]).index(
            next(t for t in DAYS+["103a"] if t.startswith(d)))))
        diffs = {d: scores[d]/sizes[d] for d in sizes}
        left = [v for d, v in diffs.items() if d != large]
        print("pairs", sum(sizes.values()), "dates", diffs, "mean", mean(diffs.values()),
              "shift", mean(null[d]/sizes[d] for d in sizes), "drop", large,
              mean(left) if left else "NA")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("s01", "retagged", "folder", "ledger"):
        p.add_argument(name, type=Path)
    p.add_argument("--rows", action="store_true")
    p.add_argument("--transfer-only", action="store_true")
    args = p.parse_args()
    hashes = {n.split("/")[-1]: h for h, n in
              (line.split() for line in Path(__file__).with_name("inputs.sha256").read_text().splitlines())}
    if args.transfer_only:
        extra = read(args.retagged, RETAG, True)
        tests = [("transfer", cues(extra, {}, list(extra)))]
    else:
        calls = read(args.s01, S01)
        other = read(args.retagged, RETAG)
        with checked(args.ledger, LEDGER).open(newline="") as f:
            sides = [int(r["right" if r["status"] == "left" else "left"])
                     for r in csv.DictReader(f) if r["status"] in ("left", "right")]
        primary = [i for i in calls if calls[i][0] in DAYS]
        tests = [("primary", cues(calls, other, primary)), ("paired", cues(calls, other, sides))]
    for name, valid in tests:
        results = {"dive": {}, "turn": {}}
        losses = {mode: Counter() for mode in results}
        for tag, rows in valid.items():
            data = sensors(args.folder, tag, hashes)
            for mode in results:
                results[mode][tag] = list(classify(tag, data, rows, mode, losses[mode]))
        for mode in results:
            print(name, mode, "losses", dict(losses[mode]))
            report(name, mode, results[mode], args.rows)


if __name__ == "__main__":
    main()
