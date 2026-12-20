"""T01. Rebuild the shallow-listener forecasts in listener-plan.md."""
import argparse
import csv
import hashlib
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from itertools import accumulate
from pathlib import Path

import numpy as np
from scipy.io import loadmat
from scipy.ndimage import median_filter

# One view per date, in descending order of non-focal five-click counts.
VIEWS = (("106a", "106b"), ("114b",), ("119b", "119a"), ("061b",),
         ("078a", "078c", "078b"), ("085a",), ("090b", "090a"))
# Seconds, as in dive.py. Allow another 30 s before suspected release.
FLAGS = {"061b": 26830, "078a": 35600, "085a": 34260, "090b": 32485,
         "106a": 30655, "106b": 32175, "114b": 23390, "119b": 31620}
SECOND = 10_000_000  # exact decimal timestamps in S01
MS2 = SECOND // 500


def checked(root, name):
    manifest = Path(__file__).with_name("inputs.sha256")
    hashes = {path: sha for sha, path in
              (s.split() for s in manifest.read_text().splitlines())}
    path = root / name
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != hashes[name]:
            raise ValueError(f"Unexpected input: {name}")
    return path


def ticks(value):
    t = Decimal(value) * SECOND
    if t != int(t):
        raise ValueError("Unexpected time precision")
    return int(t)


def dialogues(root):
    calls = defaultdict(list)
    tags = {tag for group in VIEWS for tag in group}
    with checked(root, "S01/sperm-whale-dialogues.csv").open(newline="") as stream:
        for i, r in enumerate(csv.DictReader(stream), 2):
            tag = r["REC"][2:6]
            if tag not in tags:
                continue
            gaps = [ticks(r[f"ICI{k}"]) for k in range(1, int(r["nClicks"]))]
            if any(g <= 0 for g in gaps) or int(r["Whale"]) < 1:
                raise ValueError(f"Check annotation at row {i}")
            times = list(accumulate(gaps, initial=ticks(r["TsTo"])))
            calls[tag].append((i, int(r["Whale"]), times))
    for group in VIEWS:
        counts = [sum(w > 1 and len(c) >= 5 for _, w, c in calls[tag]) for tag in group]
        if counts != sorted(counts, reverse=True) or min(counts) == 0:
            raise ValueError(f"Check tag ranking: {group}")
    return calls


def sensors(root, tag):
    year = "14" if tag[0] == "1" else "15"
    day = datetime.strptime(year + tag[:3], "%y%j").date().isoformat()
    path = checked(root, f"S06/sw{year}_{tag}prh10.mat")
    data = loadmat(path, squeeze_me=True, variable_names=["p", "pitch", "fs"])
    if data["fs"] != 10 or data["p"].shape != data["pitch"].shape:
        raise ValueError(tag)
    stop = (FLAGS[tag] - 30) * 10 if tag in FLAGS else None
    raw = data["p"][:stop]
    raw[0] = raw[1]
    depth = median_filter(raw, 5, origin=2, mode="nearest")
    return day, depth, np.degrees(data["pitch"][:stop])


@dataclass
class Event:
    day: str
    tag: str
    row: int
    fast: bool
    features: tuple
    delta: float
    state: str
    fifth: int


def select(root, tag, calls, relaxed, details, isolated):
    day, d, p = sensors(root, tag)
    marks = sorted((t, i) for i, _, ts in calls for t in ts)

    # Only marks already arrived by click five can veto a forecast.
    def conflict(row, ts):
        if isolated:
            a = bisect_left(marks, (ts[0],))
            b = bisect_right(marks, (ts[4], float("inf")))
            if any(i != row for _, i in marks[a:b]):
                return True
        for t in ts[:5]:
            a = bisect_left(marks, (t - MS2,))
            b = bisect_right(marks, (min(ts[4], t + MS2), float("inf")))
            if any(i != row for _, i in marks[a:b]):
                return True
        gaps = np.diff(ts[:5])
        for i, _, other in calls:
            if (i != row and len(other) >= 5 and other[4] <= ts[4]
                    and abs(other[0] - ts[0]) <= SECOND
                    and np.max(np.abs(gaps - np.diff(other[:5]))) <= MS2):
                return True
        return False

    def pitch(k):
        return p[k-9:k+1].mean()

    def speed(k):
        return (d[k] - d[k-50]) / 5

    def turning(k):
        return speed(k) >= .2 or pitch(k) <= -5

    count = Counter()
    events = []
    ready = 0
    candidates = []
    for i, role, ts in calls:
        if role == 1:
            count["wearer"] += 1
        elif len(ts) < 5:
            count["short"] += 1
        else:
            candidates.append((ts[4], i, ts))

    for fifth, i, ts in sorted(candidates):
        a, b = (t // (SECOND // 10) for t in (ts[0], fifth))
        if conflict(i, ts):
            reason = "marks"
        elif a < 604 or b+200 >= len(d) or not (
                np.isfinite(d[a-600:b+201]).all() and np.isfinite(p[a-60:b+1]).all()):
            reason = "coverage"
        elif d[a-50:b+1].max() > 10:
            reason = "deep"
        else:
            state = "first" if turning(a) else "fifth" if turning(b) else "clear"
            if state != "clear" and not relaxed:
                reason = "underway"
            elif fifth < ready:
                reason = "overlap"
            else:
                prior = [role for _, role, x in calls if ts[0]-60*SECOND <= x[0] < ts[0]]
                deep = np.flatnonzero(d[b-600:b+1] > 10)
                shallow = (600 - deep[-1]) / 10 if deep.size else 60
                features = (d[b], speed(b), pitch(b), pitch(b)-pitch(b-50),
                            shallow, prior.count(1), len(prior)-prior.count(1))
                events.append(Event(day, tag, i, fifth-ts[0] < SECOND//2,
                                    features, d[b+200]-d[b], state, fifth))
                ready = fifth + 20*SECOND
                reason = "kept"
        count[reason] += 1
        if details:
            print("selection", tag, i, reason)
    print(day, tag, len(calls), "calls", len(marks), "clicks", dict(sorted(count.items())))
    return events


def forecast(x, y, train):
    """Standardize and fit ridge on the training dates. Return zero for absent slopes."""
    mu, sd = x[train].mean(axis=0), x[train].std(axis=0)
    z = (x - mu) / np.where(sd > 1e-12, sd, 1)
    z[:, sd <= 1e-12] = 0
    t = z[train]
    intercept = y[train].mean()
    beta = np.linalg.solve(t.T @ t + 5*np.eye(t.shape[1]), t.T @ (y[train]-intercept))
    return np.clip(intercept + z[~train] @ beta, 0, 1), beta[-1]


def local_blocks(events):
    # Post hoc control only. Keep the order within each bout and movement state.
    blocks = defaultdict(list)
    for i, e in enumerate(events):
        if i == 0 or e.day != events[i-1].day or e.fifth-events[i-1].fifth > 120*SECOND:
            bout = i
        blocks[bout, e.state].append(i)
    for state in ("first", "fifth", "clear"):
        for speed in (True, False):
            sub = [e.delta >= 3 for e in events if e.state == state and e.fast == speed]
            print(state, "fast" if speed else "slow", f"{sum(sub)}/{len(sub)}")
    mixed = [b for b in blocks.values() if len({events[i].fast for i in b}) > 1]
    print("mixed blocks", len(mixed), "of", len(blocks), "movable rows", sum(map(len, mixed)))
    return list(blocks.values())


def score(events, details=False, controls=True, local=False):
    dates = np.array([e.day for e in events])
    groups = [dates == day for day in np.unique(dates)]
    if len(groups) < 2:
        print("Insufficient dates to fit")
        return
    x = np.array([e.features for e in events])
    fast = np.array([e.fast for e in events])
    y = np.array([e.delta >= 3 for e in events])
    base = np.zeros(len(y))
    full = np.zeros(len(y))
    for g in groups:
        base[g], _ = forecast(x, y, ~g)
        full[g], slope = forecast(np.column_stack((x, fast)), y, ~g)
        if not controls:
            continue
        print(dates[g][0], "fast, slow (deeper/total)", end=" ")
        for m in (g & fast, g & ~fast):
            print(f"{y[m].sum()}/{m.sum()}", end=" ")
        print(f"Brier {np.mean((base[g]-y[g])**2):.6f} {np.mean((full[g]-y[g])**2):.6f}"
              f" fast slope {slope:+.6f}")
    # Each day has unit total weight, even in the rotation control.
    weights = np.zeros(len(y))
    for g in groups:
        weights[g] = 1 / (len(groups)*g.sum())

    def loss(pred):
        return weights @ ((pred-y)**2)

    gain = loss(base) - loss(full)
    print("deeper/total", int(y.sum()), len(y), "fast", int(y[fast].sum()), int(fast.sum()),
          f"Brier {loss(base):.8f} {loss(full):.8f} gain {gain:+.8f}")
    if details:
        print("tag row fast state delta_m deeper base full base_miss full_miss")
        for e, target, b, f in zip(events, y, base, full):
            print(e.tag, e.row, int(e.fast), e.state, f"{e.delta:.4f}",
                  int(target), f"{b:.6f}", f"{f:.6f}", int((b >= .5) != target),
                  int((f >= .5) != target))
    if not controls:
        return
    # The history-only fit does not depend on the rotated variable.
    rotations = {"day": [np.flatnonzero(g) for g in groups]}
    if local:
        rotations["local"] = local_blocks(events)
    for kind, blocks in rotations.items():
        rng = np.random.default_rng(0)
        rotated = np.empty_like(fast)
        null = []
        for _ in range(999):
            for block in blocks:
                rotated[block] = np.roll(fast[block], rng.integers(len(block)))
            predictors = np.column_stack((x, rotated))
            for g in groups:
                full[g], _ = forecast(predictors, y, ~g)
            null.append(loss(base) - loss(full))
        tail = (1 + sum(n >= gain-1e-12 for n in null)) / 1000
        print(f"{kind} rotation gain mean {np.mean(null):+.8f} tail {tail:.3f}")
    for day in np.unique(dates):
        print("omit", day)
        score([e for e in events if e.day != day], controls=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    source = dialogues(args.root)
    for name, relaxed, alternate, isolated in (
        ("primary", False, False, False),
        ("allow underway", True, False, False),
        ("alternate view", False, True, False),
        ("alternate allowing underway", True, True, False),
        ("isolated", False, False, True),
        ("isolated allowing underway", True, False, True),
    ):
        print("==", name)
        sample = []
        for group in VIEWS:
            tag = group[1] if alternate and len(group) > 1 else group[0]
            sample.extend(select(args.root, tag, source[tag], relaxed, args.details, isolated))
        score(sample, args.details, local=(name == "allow underway"))
