"""T02: predict the next marked role from the similarity of two openings."""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import accumulate
from math import comb
from pathlib import Path

import numpy as np

SHA = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
DAYS = dict(zip("106a 114b 119a 061b 078a 085a 090a".split(),
                "2014-04-16 2014-04-24 2014-04-29 2015-03-02 2015-03-19 2015-03-26 2015-03-31".split()))
S = 10_000_000  # 100 ns units for comparisons of CSV times


@dataclass
class Call:
    row: int
    role: str
    start: int
    gaps: tuple

    @property
    def b(self):
        return self.role == "1"

    @property
    def clicks(self):
        return tuple(accumulate(self.gaps, initial=self.start))


def load(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Expected pinned S01 CSV with original line endings")
    clips, secondary = defaultdict(list), defaultdict(list)
    with path.open(encoding="utf-8", newline="") as stream:
        for i, r in enumerate(csv.DictReader(stream), 2):
            rec = r["REC"]
            if rec[2:5] not in {t[:3] for t in DAYS}:
                continue
            gaps = tuple(round(float(r[f"ICI{k}"])*S) for k in range(1, int(r["nClicks"])))
            call = Call(i, r["Whale"], round(float(r["TsTo"])*S), gaps)
            if rec[2:6] in DAYS:
                clips[rec].append(call)
            elif call.b:
                secondary[rec[2:5]].append(gaps)
    disputed = set()
    for rec, clip in clips.items():
        for c in clip:
            if c.b and any(len(c.gaps) == len(g) and
                           all(abs(u-v) < S//500 for u, v in zip(c.gaps, g))
                           for g in secondary[rec[2:5]]):
                disputed.add(c.row)
    print("REC", len(clips), "calls", sum(map(len, clips.values())),
          "clicks", sum(1+len(c.gaps) for clip in clips.values() for c in clip),
          "flagged wearer rows", len(disputed))
    return clips, disputed


@dataclass
class Trial:
    day: str
    rec: str
    rows: tuple
    features: tuple
    label: int
    continued: bool


def trials(rec, clip, disputed, lost):
    seq = sorted(clip, key=lambda c: (c.start, c.row))
    marks = [(t, c.row) for c in seq for t in c.clicks]
    starts = Counter(c.start for c in seq)

    def crowded(c, n):
        return any(j != c.row and abs(t-u) <= S//100
                   for t in c.clicks[:n] for u, j in marks)

    for i, a in enumerate(seq):
        if a.b:
            continue
        t = a.start
        freeze = t + S
        past = seq[:i]
        b = next((c for c in reversed(past) if c.b and c.start < t), None)
        nxt = seq[i+1] if i+1 < len(seq) else None
        if starts[t] != 1:
            lost["tied A"] += 1
            continue
        if b is None or t-b.start > 8*S:
            lost["no recent B"] += 1
            continue
        if starts[b.start] != 1 or b.row in disputed:
            lost["ambiguous B"] += 1
            continue
        if any(c.start+sum(c.gaps) > t for c in past):
            lost["prior overlap"] += 1
            continue
        if nxt and nxt.start <= freeze:
            lost["next start by freeze"] += 1
            continue
        visible = [z for z in a.clicks if z <= freeze]
        if len(visible) < 4 or len(b.gaps) < 3 or min(a.gaps[:3]+b.gaps[:3]) <= 0:
            lost["incomplete opening"] += 1
            continue
        if freeze-visible[-1] < S//10:
            lost["last mark too recent"] += 1
            continue
        if crowded(a, 4) or crowded(b, 4):
            lost["competing opening marks"] += 1
            continue
        spans = [sum(c.gaps[:3]) for c in (a, b)]
        shares = [g/d for c, d in zip((a, b), spans) for g in c.gaps[:3]]
        recent = [c for c in past if c.start >= t-8*S]
        nb = sum(c.b for c in recent)
        features = (*shares, spans[0]/S, spans[1]/S, (t-b.start)/S,
                    int(past[-1].b), nb, len(recent)-nb, len(visible), (freeze-visible[-1])/S)
        if not nxt:
            lost["no further mark"] += 1
        elif nxt.start > freeze+8*S:
            lost["later than horizon"] += 1
        elif nxt.row in disputed or crowded(nxt, 1):
            lost["ambiguous target"] += 1
        else:
            yield Trial(DAYS[rec[2:6]], rec, (b.row, a.row, nxt.row), features,
                        int(nxt.b), a.clicks[-1] > freeze)


def sigmoid(z):
    return np.exp(-np.logaddexp(0, -z))


def fit(x, y):
    """Standardize on training dates. Damped Newton, unpenalized intercept."""
    mu, sd = x.mean(0), x.std(0)
    sd[np.ptp(x, axis=0) == 0] = 1
    z = np.column_stack((np.ones(len(x)), (x-mu)/sd))
    penalty = np.eye(z.shape[1])
    penalty[0, 0] = 0
    w = np.zeros(z.shape[1])

    def loss(v):
        return np.logaddexp(0, (1-2*y)*(z@v)).sum() + 0.5*v@penalty@v

    for _ in range(80):
        p = sigmoid(z@w)
        grad = z.T@(p-y) + penalty@w
        step = np.linalg.solve((z.T*(p*(1-p)))@z + penalty, grad)
        if max(abs(step)) < 1e-8:
            coef = w[1:]/sd
            return w[0]-mu@coef, coef
        while loss(w-step) > loss(w)+1e-12:
            step *= .5
        w -= step
    raise ArithmeticError("fit did not converge")


def similarity(a, b):
    return 1 - np.abs(a-b).sum(axis=1)/2


def evaluate(events, rows=False):
    x = np.array([e.features for e in events])
    x = np.column_stack((x, similarity(x[:, :3], x[:, 3:6])))
    y = np.array([e.label for e in events])
    days = np.array([e.day for e in events])
    summary, rotated = [], []
    print("day         n  B   history   with_match    gain     slope   movable  real    shifted")
    for day in sorted(set(days)):
        test = days == day
        fold = [e for e in events if e.day == day]
        z, obs = x[test], y[test]
        intercept, coef = fit(x[~test, :-1], y[~test])
        base = sigmoid(intercept + z[:, :-1]@coef)
        intercept, coef = fit(x[~test], y[~test])
        logit = intercept + z@coef
        plus = sigmoid(logit)
        ref, score = ((base-obs)**2).mean(), ((plus-obs)**2).mean()
        summary.append((ref, score, coef[-1]))
        groups, control = defaultdict(list), []
        for i, e in enumerate(fold):
            groups[e.rec].append(i)
        for idx in groups.values():
            if len(idx) < 2:
                continue
            null = []
            for k in range(1, len(idx)):
                fake = similarity(z[idx, :3], np.roll(z[idx, 3:6], k, axis=0))
                pred = sigmoid(logit[idx] + coef[-1]*(fake-z[idx, -1]))
                null.append((pred-obs[idx])**2)
            control.extend(zip((plus[idx]-obs[idx])**2, np.mean(null, axis=0)))
        msg = ""
        if control:
            real, shifted = np.mean(control, axis=0)
            rotated.append((real, shifted))
            msg = f"{real:.6f} {shifted:.6f}"
        print(f"{day} {len(fold):3} {sum(obs):3} {ref:.6f} {score:.6f} {ref-score:+.6f} "
              f"{coef[-1]:+.4f} {len(control):5} {msg}".rstrip())
        if rows:
            print("B,A,next,B_next,similarity,baseline,augmented,A_continues")
            for i, e in enumerate(fold):
                print(*e.rows, e.label, f"{z[i,-1]:.8f}", f"{base[i]:.8f}",
                      f"{plus[i]:.8f}", int(e.continued), sep=",")
    ref, score, slope = np.transpose(summary)
    n, wins = np.count_nonzero(ref != score), np.count_nonzero(ref > score)
    sign = sum(comb(n, k) for k in range(wins, n+1)) / 2**n
    print(f"Date means {ref.mean():.7f} vs {score.mean():.7f}, gain {(ref-score).mean():+.7f}, "
          f"wins {wins}/{n}, p={sign:.5f}, median slope {np.median(slope):+.5f}")
    if rotated:
        real, shifted = np.mean(rotated, axis=0)
        print(f"Rotation on {len(rotated)} dates: {real:.7f} vs {shifted:.7f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    clips, disputed = load(args.source)
    lost = Counter()
    events = [e for rec, clip in clips.items() for e in trials(rec, clip, disputed, lost)]
    assert len({e.rows[2] for e in events}) == len(events)
    assert lost.total()+len(events) == sum(not c.b for g in clips.values() for c in g)
    print("A candidates", lost.total()+len(events), dict(lost))
    print("Scored", len(events), "B next", sum(e.label for e in events),
          "REC", len({e.rec for e in events}), "distinct B histories", len({e.rows[0] for e in events}))
    roles = {c.row: c.role for clip in clips.values() for c in clip}
    others = [e.rows for e in events if not e.label]
    same = sum(roles[a] == roles[y] for _, a, y in others)
    print("Other starts by local label: same as A", same, "third role", len(others)-same)
    evaluate(events, args.rows)
    counts = Counter(e.day for e in events)
    big = min(counts, key=lambda d: (-counts[d], d))
    print("Refit without", big)
    evaluate([e for e in events if e.day != big])
    print("A continued after freeze", sum(e.continued for e in events))
    if any(e.continued for e in events):
        evaluate([e for e in events if not e.continued])


if __name__ == "__main__":
    main()
