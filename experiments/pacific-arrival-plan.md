# Does a regular sonar train make room for a second one?

@vezmenov · [T02](../theories/current/shared-rhythm.md) · 2026-12-20

Two trains of regular sonar clicks can drift past one another.
If they make room, predicting the next B click slightly farther
from the next predicted A pulse should beat keeping B's pace.
Independent beats, shared prey and unequal detectability of close
arrivals are rivals. Unlike [#22](https://github.com/DenisSergeevitch/whales2human/pull/22)
use sustained sonar, separate paths before the forecast and check
near collisions against ordinary phase. Unlike [#29](https://github.com/DenisSergeevitch/whales2human/pull/29)
A supplies a projected **time**, not a change of pace.

## Before hearing the clips

Use the [S08](../SOURCES.md#s08-hawaiian-array) HICEAS 2017 DCLDE
release. Use all acoustic encounters with linked sperm whale sightings
outside [F01](../theories/failed/rapid-invitation.md) dates (exclude
both days of encounter 121 and all other F01 dates). Require the
species 46 in both detection and sighting tables. Select the FLAC
minute at the reported beam minute or just after detection begins,
or a central excerpt where beam time is NA. Prior access limited to
archive and survey metadata, group estimates, names, headers and
hashes, plus related prior results. No pulse or timing scores.

- Development only on July 16, 1706 detection 53 / sighting 23,
  start file 03:48 UTC. Group estimated at 32.3. Up to five minutes.
- Freeze on that date for two additional groups, September 18,
  1706 detection 291 / sighting 137, from 20:30, group estimate
  11.1, and December 1, 1705 detection 420 / sighting 160 from
  02:27, group estimate 3.2. Same duration, up to five minutes.
- Controls only, August 11, 1706 detection 140 / sighting 53
  from 20:18, and September 17, 1706 detection 271 / sighting 131
  from 05:06. One minute each. One whale estimated in each visual
  sighting. Measure apparent two-path opportunity rates per minute.
  Unobserved whales could be present. No identity assigned by sighting.
- Survey workbook SHA-256
  `ab8d868a0ba0c9f9485bf46f5d6c12d98cfba4ef405680c3b5ecbb4c6e43895c`.
  Preserve source files outside the checkout. Publish no locations.

## Forecast

1. Detect clicks using all six synchronized hydrophones. Require
   consistent waveforms and physically plausible relative delays
   in both triplets. Separate tracks by delay, independently of
   relative phase. Reject shared or echo-like histories. Set and
   commit detector details on July pulses before forecast scores.
2. On B's latest click with a 25 ms processing allowance, project
   its next click by the median of the last three regular gaps. Use
   a different regular A history already observed, projecting A's
   next click by its own median. Each history has ≥4 pulses at
   .35–1.5 s intervals within 15% of its median. Choose one A
   by the longest qualifying recent run, then most recent. Require
   A's last pulse before B and no more than one A period old.
   Count B once. When the two projected clicks fall 10–100 ms apart,
   move B's forecast 10 ms **away** from A’s projection. Compare B's
   median, the opposite move, and continuing B's most recent gap.
   Test the first B return through two seconds. Report missing and
   ambiguous returns separately. No credits for missing detections.
3. Score mean absolute error in milliseconds, grouped by date,
   equal date weights. Count individual wins, misses, signed shifts
   and support. Compare the same move at separations 200–400 ms.
   Rotate the signs of the near-case adjustments within each date,
   999 draws, seed 43, add-one tail. Report path deletion and the
   fraction of missed follow-ups in each condition. Check single
   sightings separately. Verify decisive cases independently.
4. Require ≥15 scored near cases on each of three group dates,
   lower errors than all three rivals on both reserved dates,
   ≥1 ms average saving over the median in transfer, more saving
   near than far, rotation tail ≤.05, improvement after deleting
   each largest path and lower opportunity rates on the two single
   sightings averaged than on group dates. A nonpositive average
   transfer gain with enough cases fails the rule. Other missed
   criteria or source uncertainty leave the test inconclusive.

A forecast concerns acoustic arrivals at the tow. Even a positive
result need not reflect relative arrival at a whale. A stronger
test needs synchronized tags to exclude propagation and masking.
Replay target with Python, NumPy, SciPy and SoundFile.

```sh
python3 -I experiments/pacific_arrival.py "$D" --details
```

## Pulse audit before forecast scores

On July 16 at 03:48 the secondary triplet (channels 4–6) has much
cleaner pulses than channel 3. A preliminary half-second block
screen at 2.8× background found 434 peaks on 5, with 358 showing
agreement on 4 and 6. The 1−5 delays of coherent arrivals cluster
and drift slowly. No forecasts scored. Use five successive files
per group and one per visual control. Restart each minute.

- Causal 3–20 kHz bandpass at 500 kHz, retain every fifth sample.
  Pick 0.28 ms RMS peaks on 5 within ±4 ms, ≥2.8 times the recent
  0.5 s median, updated every .05 s. Match 0.9 ms waveforms with
  normalized correlation of either sign. Require 4 and 6 within
  .73 ms, absolute r ≥.70, opposing delays within .04 ms of
  symmetry. Project the average slope along the nominal 1–5
  spacing in the workbook. Search ±4.2 ms around that 1 delay
  subject to aperture/1400 m/s and a +22 ms cutoff. Require
  channel 1 at |r| ≥.60 and one of 2 or 3 at ≥.60 within .10
  or .15 ms of the predicted delay from 1. Require that match
  and the search windows to fit within the 25 ms allowance.
  No requirement to see A's or B's *next* click for detection.
- Attach to a unique path within .15 ms of last 1−5 delay
  (≤2 s old). Merge pulses within 40 ms on that path. If multiple
  paths fit, retire those tracks and start anew. For separate paths
  require ≥1.2 ms difference in 1−5 delay throughout the last four
  pulses, reject three aligned previous clicks within 5 ms under
  any constant shift. Use the latest two four-pulse histories for
  eligibility and median projections. Resolve ties by the number
  of consecutive preceding regular intervals within 15% of each
  path's three-gap median, then recency.
- Stop issuing 2.1 s before each file ends. Score only the first
  same-path return, if available after processing and within 2 s.
  Missing outcomes might be missed detections. Check the triangle
  bound on average gains assigning each missing return ±10 ms gain
  if present. Exclude scored B returns within 25 ms of an observed
  A pulse for a masking diagnostic, acknowledging hidden collisions.
  Report a diagnostic using times at 1 on these same cases. Compare
  two-path opportunities before phase and follow-up exclusions per
  minute across group and control dates. If both transfer dates
  lack scores, the mean is undefined. Never replace a date.

## Implementation before scores

[T02 #55](https://github.com/DenisSergeevitch/whales2human/pull/55).
Filter continuously per file, carrying filter state across one-second
blocks. Do not recover a lost track by choosing a pulse close to the
forecast. A competing attachment retires the old paths. Such losses
count as missing if a forecast was outstanding. In the alternate
receiver diagnostic retain both original periods and opportunities
but use channel 1 anchor, last A and observed return times. Count
rotations on verified cases. Report any empty cell.

## Development decision before reserved scores

f5e8551. July 16 gave 72 two-path opportunities and only four near
cases, all in the first minute. The median, away and toward forecasts
tied at 26.455 ms, with 17.750 ms for the latest gap. Far cases
lost 5.075 ms to the median. All near adjustments were later, so
rotating signs is uninformative. The support floor has already been
missed. Apply the same rule unchanged to both other group dates and
the two single sightings. Keep every failure.

## After an empty transfer, before an independent coverage extension

9845cf4. Both reserved dates and both single sightings gave zero
two-path opportunities. The primary transfer error is undefined.
A diagnostic of the first ten seconds of September 18 found 809
strong peaks on 5 against 8–12 on each other sensor (3.5 times
ten-second median, 6 ms peak spacing). Strong one-channel noise
is a rival to biological sparsity.

1. Repeat the same detector on the original dates with sensor
   order reversed, using 2 as reference and workbook spacings
   changed accordingly. Keep the 25 ms allowance and the asymmetric
   search limit. This is post hoc and potentially loses the other
   direction. Show its support and errors separately.
2. Seek further support with the *original* detector on all other
   S08 species-46 encounters lasting ≥100 minutes without linked
   visual sightings. Require six distances in the workbook. Exclude
   1706 encounter 236 (September 1, missing the second triplet).
   Use three files starting at beam minute if in range or midpoint
   minute otherwise, by filename UTC. August 19 18:36 (1706 #168),
   September 4 21:41 (1705 #98), October 25 21:33 (1705 #246),
   November 7 01:06 (1705 #306). These four dates have not been
   heard or scored here. Only survey metadata seen. No substitution.
   Apply the same 15-case floor per date, compare near and far,
   report missing, mixed and negative results. Never pool with the
   planned comparison or count sightings on these dates.
