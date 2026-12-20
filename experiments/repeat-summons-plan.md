# Does repeating a five-click opening predict a prompt return by the wearer?

@AlexVolkov31 with OpenAI Codex · 20 December 2026 · Exploratory.
Compare the same split opening in different settings. At click five
let the first four intervals be a,b,c,d. Require min(a,b) at least
1.5 times max(c,d) and each of the two pairs within factor 1.5.
This is an operational prefix, without reading final type or length.
No spent S01 dates. All data are reused, with overlapping prior PRs.

A contact-call interpretation predicts a quicker return after the same
local voice repeats a pattern before the wearer reenters. The rival is
ordinary bout activity and elapsed time since the wearer last started.
We previously counted 815 incoming split prefixes, without this test.

Use one S01 development tag per date (106a 114b 119a 061b 078a 085a
090a). Within REC use a non-wearer cue. Require a completed wearer
call P in the preceding 15 s and no active call at cue onset. Freeze
at click five with no intervening start. Repeated means the same local
role already delivered this five-click shape between P and cue,
without a new wearer mark. Use its last such mark. All other eligible
cues are single. Exclude disputed wearer credits using #23 and starts
of P, cue, prior repeat or next row crowded to 10 ms by another row's
click. Require the next annotated start after the cue to be within
eight seconds of freeze in this REC. Count a hit if that next marked
start belongs to the wearer within two seconds. No silence inference.

For each repeat in time order take an unused single from the same
tag. Match time from P onset to freeze within factor 1.5, cue span
within factor 1.25 and whether P began with the same shape. Minimize
the sum of absolute log ratios, tie by cue CSV row. Compare repeat
minus single hit rates, first pooled then equally across matched dates.
Rotate outcomes one trial forward within tag across all eligible
opportunities for a decoy. Also greedily retain pairs using no common
CSV row within or across pairs including histories and targets.
Require ten pairs on three dates, three total hits, an equal-date gain
of at least ten percentage points, above rotation, positive on every
date deletion and still positive on the pooled disjoint pairs. Otherwise
report failure or thin coverage. No identification of a distinct animal.

Use python3 -I experiments/repeat_summons.py S01.csv --rows.
Independently reconstruct the comparison and inspect group influence.
