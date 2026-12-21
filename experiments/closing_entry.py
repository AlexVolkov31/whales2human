"""T03. Remaining clicks and annotated next voices. See closing-entry-plan.md."""
import csv
import runpy
import sys
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
from statistics import mean
from typing import NamedTuple

W01 = runpy.run_path(str(Path(__file__).with_name("closing.py")))
DEV = "106a 114b 119a 061b 078a 085a 090a".split()
LATE = "091b 097a 100b 115b 133b 134a".split()
RETAG = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"


class Call(NamedTuple):
    row: int
    rec: str
    t: float | str  # time within an S01 tag or calendar date in S02
    g: tuple
    focal: bool

    @property
    def tag(self):
        return self.rec[2:6]


def table(file, digest):
    if sha256(file.read_bytes()).hexdigest() != digest:
        raise ValueError(file)
    with file.open(encoding="utf-8-sig", newline="") as f:
        yield from enumerate(csv.DictReader(f), 2)


def local(file, retag):
    for n, r in table(file, RETAG if retag else W01["HASHES"]["dominica"]):
        if retag and r["Focal"] not in ("1.0", "0.0"):
            continue
        g = tuple(float(r[f"ICI{k}"]) for k in range(1, min(int(r["nClicks"]), 41)))
        yield Call(n, r["REC"], float(r["TsTo"]), g,
                   r["Focal"] == "1.0" if retag else r["Whale"] == "1")


def eligible(rows, retags):
    lookup, by_day, clips = defaultdict(list), defaultdict(list), defaultdict(list)
    for x in retags:
        lookup[x.tag, len(x.g)].append(x)
    for x in rows:
        by_day[x.tag[:3], len(x.g)].append(x)
        clips[x.rec].append(x)
    allowed = set()
    audit = Counter()
    for x in rows:
        if x.tag not in DEV + LATE:
            continue
        if any(y.tag != x.tag and all(abs(a-b) <= .002 for a, b in zip(x.g, y.g))
               for y in by_day[x.tag[:3], len(x.g)]):
            audit["cross-tag"] += 1
            continue
        near = [y for y in lookup[x.tag, len(x.g)] if abs(x.t-y.t) <= .01000001
                and all(abs(a-b) <= .00100001 for a, b in zip(x.g, y.g))]
        if len(near) == 1 and near[0].focal == x.focal:
            allowed.add(x.row)
        else:
            audit["unconfirmed"] += 1
    print("S01", len(rows), "eligible role rows", len(allowed), dict(audit))
    return clips, allowed


def response(x, k, clips, allowed):
    t = x.t + sum(x.g[:k])
    block = clips[x.rec]
    if max(y.t+sum(y.g) for y in block) < t+2:
        return None, "edge"
    opposite = [y for y in block if y.focal != x.focal]
    if any(y.t <= t <= y.t+sum(y.g) for y in opposite):
        return None, "ongoing"
    later = sorted((y.t-t, y.row) for y in opposite if t < y.t <= t+2)
    if later and later[0][1] not in allowed:
        return None, "uncertain"
    return (later[0][0] if later else 2.), "ok"


def opening(g):
    if len(g) < 8:
        return None
    return W01["opening"](g)


def trigger(g):
    # k gaps have been heard by the prediction click.
    return next((i+1 for i in range(7, len(g)) if g[i] >= .1), None)


def pairs(rows, group, context=None):
    by_group = defaultdict(list)
    pace = {}
    for x in rows:
        p = opening(x.g)
        if p is not None:
            pace[x.row] = p
            by_group[group(x)].append(x)
    taken, audit = set(), Counter()
    for x in rows:
        k = trigger(x.g)
        if x.row not in pace or k is None:
            continue
        if x.row in taken:
            audit["already peer"] += 1
            continue
        if context:
            lag, reason = response(x, k, *context)
            if lag is None:
                audit[reason] += 1
                continue
        else:
            lag = int(len(x.g)-k in (1, 2))
        options = []
        for y in by_group[group(x)]:
            if y.row in taken or len(y.g) < k or max(y.g[7:k]) >= .1:
                continue
            dt = abs(sum(x.g[:k-1])-sum(y.g[:k-1]))
            dp = abs(pace[x.row]-pace[y.row])
            if dt > .10000001 or dp > .01000001:
                continue
            if context:
                other, _ = response(y, k, *context)
                if other is None:
                    continue
            else:
                other = int(len(y.g)-k in (1, 2))
            options.append((dt+4*dp, y.row, other, len(y.g)-k))
        if not options:
            audit["no peer"] += 1
            continue
        _, peer, other, peer_left = min(options)
        taken.update((x.row, peer))
        audit["paired"] += 1
        # The last two fields are descriptive suffix counts, never used in ranking.
        print("pair", *group(x), x.row, peer, k+1, lag, other, len(x.g)-k, peer_left)
        yield x, lag, other
    print("openings", len(pace), "alarms", sum(audit.values()), dict(audit))


def contrast(groups):
    """Equal weight per date. Exact one-sided sign flips, exploratory."""
    if not groups:
        return "no pairs"
    means = [mean(g) for g in groups.values()]
    top = max(groups, key=lambda d: (len(groups[d]), d))
    other = [mean(g) for d, g in groups.items() if d != top]
    p = sum(sum(x*s for x, s in zip(means, signs)) >= sum(means)-1e-10
            for signs in product((-1, 1), repeat=len(means))) / 2**len(means)
    return (f"days={len(groups)} gain={mean(means):.6f} p={p:.6f} "
            f"omit={top} remaining={mean(other) if other else None}")


def listener(file, retag):
    rows = list(local(file, False))
    clips, ok = eligible(rows, local(retag, True))
    # W01's seven-place export for Dominica. Use the source times for follow-up.
    confirmed = [x._replace(g=tuple(round(a, 7) for a in x.g)) for x in rows
                 if x.row in ok and opening(x.g) and max(x.g[:2]) <= .23+1e-10]
    matches = list(pairs(confirmed, lambda x: (x.tag, int(x.focal)), (clips, ok)))
    for name, tags in [("development", DEV), ("later", LATE), ("all", DEV+LATE)]:
        days, floor = defaultdict(list), defaultdict(list)
        for x, a, b in matches:
            if x.tag in tags:
                days[x.tag].append(b-a)
                floor[x.tag].append(max(.1, b)-max(.1, a))
        print(name, sum(map(len, days.values())), contrast(days), "100ms", contrast(floor))


def pacific(file):
    rows = []
    for n, r in table(file, W01["HASHES"]["pacific"]):
        if r["clan_name"] in ("", "#N/A"):
            continue
        g = [float(v or 0) for k, v in r.items() if k.startswith("ICI")]
        while g and not g[-1]:
            g.pop()
        rows.append(Call(n, r["clan_name"], r["date"], tuple(g), False))
    report = defaultdict(list)
    for x, a, b in pairs(rows, lambda x: (x.rec, x.t)):
        report[x.rec].append((x.t, a, b))
    for clan in sorted({x.rec for x in rows}):
        data = report[clan]
        days = defaultdict(list)
        for d, a, b in data:
            days[d].append(a-b)
        print(clan, len(data), sum(a for _, a, _ in data), sum(b for _, _, b in data),
              contrast(days))


if __name__ == "__main__":
    s01, s19a, s02 = map(Path, sys.argv[1:])
    listener(s01, s19a)
    pacific(s02)
