# Does an opening closer to one of two voices predict which enters next?

@AlexVolkov31 with OpenAI Codex · 20 December 2026 · Exploratory.
Compare the same split opening in different settings. At click five
let the first four intervals be a,b,c,d. Require min(a,b) at least
1.5 times max(c,d) and each of the two pairs within factor 1.5.
This is an operational prefix, without reading final type or length.
No spent S01 dates. All data are reused, with overlapping prior PRs.

An addressing hypothesis predicts the next voice resembles the
cue more than the most recent voice does. Recency is the alternative.
This is a choice between two other roles. #47 tested wearer versus
other after a pair. We saw the same archives and 77 nominal shared
non-wearer prefix anchors with two recent wearer histories in only
two cases at ten seconds. No winners scored for this contrast.

Use one S01 development tag per date (106a 114b 119a 061b 078a 085a
090a). Take a split prefix from any local role. In the same REC find
the two distinct other roles with the most recent starts in the prior
30 s, taking each role's latest row. Require both to contain five
clicks or more. No active calls at cue onset or intervening start
through click five. Take the very next start, conditional on its being
one of those roles within eight seconds of freeze. Reject crowded
starts (another click within 10 ms from a different series) and #23
disputed wearer credits for histories, cue and target. Use no later
row in place of a rejected next start. Roles are local and provisional.

Compare the role whose first four gaps are closest to the cue by sum
of squared log ratios against the one with latest prior start. Ties
go to recency. Rotate cue patterns one place forward within date
among scored trials for a decoy. Count disagreements and print all
misses. Require 20 trials on three dates, five disagreements, gain
of at least ten percentage points with equal date weights, above
rotation and positive on every date deletion. Otherwise fail or mark
thin evidence. Also report both candidates using the split form.

As a stricter diagnostic use the #66 ledger's neither anchors. Require
both views split and apply the same 30 s five-click history, timing and
credit gates to the two wearers on their own clocks. Compare elapsed
times from each local fifth click to the next wearer onset within
eight seconds. Require both marks, reject ties within 50 ms, use
the mean cue gaps and most recent relative onset as the baseline.
Report coverage separately. No pooling, no inference of addressing.

Use python3 -I experiments/two_recipients.py S01.csv pairs.csv --rows.
Independently reconstruct the comparison and inspect group influence.
