# T01 · Can an incoming opening predict a new dive or a turn from steady travel?

@AlexVolkov31 with OpenAI Codex · 20 December 2026. **Exploratory**.
Previously saw W02/F02, #1, #2, #13, #14, #21, #39 and the plans in
#59/60. S01 is reused. Saw schemas and tag inventory, no outcome windows
for this test. Earlier movement or common activity is the main rival.
This tests onset after a completed acoustic cue.

## Sample and timing

Take the seven S01 development days only, one listener tag per date
(106a, 114b, 119a, 061b, 078a, 085a, 090a, fixed as in #23). Require
a non-1 role and a unique same-tag non-focal mark in Assayag et al.
(aab40e2) within 10 ms, equal length, all gaps within 1 ms. Reject a
competing mark from another row within 10 ms of any first five clicks.
For firmer direction run a separate diagnostic using only the two-view
single-side agreements of #66, on the non-credited tag. Never combine
the two sets. Keep the separate sw103a (12 April 2016, reannotation only)
for one transfer after freezing code. Known to other analysts, outside
the launch S01 dates. No tuning on this deployment.

At the fifth click forecast a higher risk after a fast opening (span
<0.5 s). Require five positive-time clicks. Pair S06 10 Hz traces to
tag times. Use only samples through the cue for baseline state. Require
complete windows and the W02 release cutoffs, no missing values. Use
heading and pitch in radians, heading differences wrapped at pi.
Report two prespecified outcomes separately.

1. Primary. Depth <=10 m at freeze, no mean downward speed above
   0.3 m/s from 5 s before onset to onset or from onset to freeze,
   pitch not below −5 degrees at onset or freeze. Predict a sustained
   descent to >=30 m within 60 s of freeze, staying >=20 m during
   the next ten seconds. List coverage and departures already moving.
2. Secondary. No marked turn in progress. Require the full heading
   trajectory from 5 s before onset through freeze within 10 degrees of
   heading at freeze and absolute pitch under 60 degrees throughout the
   evaluation window. Predict a change from freeze heading of >=30
   degrees for 2 continuous seconds completed in the next 10 s.
   This is a heading change, with no inferred bearing to a caller.

## Comparisons

For each outcome retain earliest non-overlapping eligible windows in tag
order (70 s or 10 s after freeze). Compare each fast call to the nearest
slow call on that tag by summed squared distances in depth / 10 m,
pre-onset vertical speed / 0.3 m/s, pitch / 10 degrees, absolute prior
heading change / 10 degrees and time / 600 s. Require time within 30 min,
differences <=10 m depth, 0.3 m/s speed, 10 degrees pitch, 10 degrees
heading change. Greedy, no reuse, ties by source row. Report raw and
paired counts, exclusions and date-weighted risk differences. Challenge
with all nonzero rotations of the outcomes within tag, holding matched
pairs fixed. Drop the largest contributing date (earliest on ties).
Require >=10 pairs on >=3 dates and >=3 events per endpoint for a
directional verdict. Seek at least +10 percentage points, above the
shifted mean and positive after deletion. Otherwise report failure or
insufficient support. A single transfer day can only check direction.
No intent, hearing or causality claim.

Use `python3 -I experiments/new_movement.py S01.csv retagged.csv S06/ paired.csv --rows`.
Independently verify eligible cases, matched events and negative controls.
If no sensor coverage exists, record the exact gap. Do not replace
onsets by ongoing movement to improve counts.
