# After the same opening does the other tag move toward the credited caller’s depth?

@AlexVolkov31 with OpenAI Codex · 20 December 2026 · Exploratory.
Compare the same split opening in different settings. At click five
let the first four intervals be a,b,c,d. Require min(a,b) at least
1.5 times max(c,d) and each of the two pairs within factor 1.5.
This is an operational prefix, without reading final type or length.
No spent S01 dates. All data are reused, with overlapping prior PRs.

A coordination hypothesis predicts a shift of the other animal
toward the caller's level. Caller motion alone can shrink a gap.
Unlike #49 score only the other tag against a fixed initial level.
We have previously analyzed these inputs and inspected prefix counts.
We have not scored this movement test.

Use the 97 candidate single-side anchors from #66, requiring the
shape on both views. Require no #23 conflict on the credited side
and no competing start through click five within either REC. Use
the fifth click on each clock as the forecast origin. Use S06 10 Hz
pressure, the trailing five-sample median at or before the clock,
with five seconds of earlier history and five seconds of follow-up.
Require finite data within deployment cutoffs as in #75. Seek at
least two metres of separation at freeze. Greedily keep the first
window per tag pair and then nonoverlapping windows on both tags,
including history, in left clock order. Do not count another view
as a separate observation.

Baseline predicts the listener's depth in five seconds by continuing
its own net depth change over the previous five seconds, floored at
zero. The cue forecast shifts the baseline by 0.5 m toward the
credited side's depth at freeze, capped there. Do not pull it back
if already projected to reach or pass that level. Compare absolute
errors on the same listener outcomes. Repeat both computations with
both clocks moved 30 s earlier, including the separation rule, on the
retained events. Report paired real and shifted gains on the common
subset. Also record movements of at least 0.5 m toward the initial
level from a prior five-second change smaller than 0.5 m in magnitude.

Require ten nonoverlapping windows over three dates, five shifted
comparisons, at least 0.10 m mean error saved giving dates equal
weight, positive after deleting any date, and a larger pooled saving
on real than shifted clocks on the common subset. Otherwise fail or
report thin coverage. A depth change is not social approach.

Use python3 -I experiments/listener_level.py S01.csv pairs.csv S06/ --rows.
Independently reconstruct the comparison and inspect group influence.
