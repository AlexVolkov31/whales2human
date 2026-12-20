# Did two regular sonar trains leave extra time between clicks?

[T02](shared-rhythm.md) · [#55](https://github.com/DenisSergeevitch/whales2human/pull/55) · @vezmenov · 2026-12-20

**Inconclusive.** Only four forecasts qualified, all in one minute of
development audio. Moving each forecast 10 ms away from the other
train's expected click helped twice and hurt twice. Using the most
recent interval of the train being predicted beat both forecasts.
Neither reserved date supplied an eligible pair.

## What reached the receivers

We used [NOAA PIFSC's HICEAS 2017 array](../../SOURCES.md#s08-hawaiian-array).
The [plan](../../experiments/pacific-arrival-plan.md) names the survey
detections and the [manifest](../../experiments/pacific-arrival.sha256)
identifies every minute. We excluded the dates used by
[F01](../failed/rapid-invitation.md#hawaii). The six sensors provide
simultaneous views. A sighting estimates group size independently of
this detector but cannot identify which animals produced a click.

We used relative delays to assign paths before comparing rhythms.
We matched a reference pulse to both its neighbors and at least two
sensors on the other end of the tow. Each train needed four regular
pulses. We kept at least 1.2 ms between the two histories' measured
delays across the tow and vetoed three coincident pulses under a
fixed shift. This can reject real synchrony too. Moving reflections,
other species, uneven masking and changes in bearing remain possible.
Labels A and B refer only to paths within a file.

At 25 ms after B's click we forecast its next arrival within 2 s
from the median of B's last three gaps. We compared that forecast
with the time of A's last click plus A's own median. For predicted
separations of 10–100 ms we moved B's forecast 10 ms farther away.
The same adjustment at 200–400 ms tests whether any gain is specific
to close approaches. Neither a shared prey field nor arrival times
at a whale are measured.

## Where the opportunities disappeared

Counts are per date in 2017. Peaks passed the reference threshold.
Retained pulses survived the waveform, delay and merge filters.
Regular B excludes the file edge. Pairs precede the phase condition.

| Date | Sample | min | Peaks | Retained | Regular B | Pairs |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Jul 16 | Development | 5 | 3,852 | 2,511 | 303 | 72 |
| Sep 18 | Reserved | 5 | 25,292 | 24 | 0 | 0 |
| Dec 1 | Reserved | 5 | 2,007 | 74 | 0 | 0 |
| Aug 11 | Single sighting | 1 | 214 | 56 | 0 | 0 |
| Sep 17 | Single sighting | 1 | 351 | 5 | 0 | 0 |
| Aug 19 | Acoustic extension | 3 | 47 | 22 | 0 | 0 |
| Sep 4 | Acoustic extension | 3 | 1,435 | 0 | 0 | 0 |
| Oct 25 | Acoustic extension | 3 | 1,062 | 81 | 1 | 0 |
| Nov 7 | Acoustic extension | 3 | 858 | 41 | 0 | 0 |

July gave 44, 14, 4, 3 and 7 opportunities by minute. Of the 2,511
retained pulses, 87 hit the edge rule, 2,121 lacked regular history
and 231 had no qualifying A. Of 72 pairs, 38 were outside both
phase bands. The apparent difference of 4.8 pairs/min across group
sightings versus zero across single sightings comes entirely from July.
On September 18, 25,237 peaks failed at the reference triplet alone.
Noise on sensor 5 is plausible. The detector cannot measure silence.

## Every close approach

Seconds from the start of `1706_20170716_034821_568.flac`. Gaps
in ms. All shifts were later. The same two paths traded roles.

| B time | A → B | Projected separation | B median | Away | Actual | Gain |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 6.74119 | 13 → 1 | 63.78 | 583.64 | 593.64 | 550.85 | −10 |
| 10.68815 | 1 → 13 | 73.58 | 658.64 | 668.64 | 669.11 | +10 |
| 11.35726 | 1 → 13 | 74.24 | 658.64 | 668.64 | 681.97 | +10 |
| 18.39502 | 133 → 132 | 81.00 | 605.89 | 615.89 | 566.66 | −10 |

All four had a return. Mean absolute error was **26.455 ms** for the
median, moving away or moving toward A. B's latest gap gave **17.750
ms**. Rotating four identical signs changes nothing (tail 1.000).
Excluding the first case for a possible collision within 25 ms of an
A pulse leaves +3.333 ms. Using the other end of the array gives
zero gain. Deleting a path gives −10 to +3.333 ms, with −10 after
removing either most frequent path. No inference from four trials
as independent observations is warranted.

For wider separations, 26 of 30 had a usable first return. Moving
away lost on 20 and won on six. Error rose from 64.944 to 70.018 ms
versus 63.621 toward A and 59.317 repeating B's last gap. Even
assigning each missing case a gain of ±10 ms, the full possible
range for average saving was −5.731 to −3.065 ms. Ambiguous
attachments retire a path and can cause missing follow-up. We never
replace a missing return with a later pulse.

## Attempts to recover coverage

The plan required 15 close cases per group date. Both reserved
errors are **undefined**. After that failure, reversing sensor order
left 657, 92, 57, 48 and 3 retained pulses in the first five rows'
order, with zero pairs. The asymmetric delay search can lose a
direction. A [separately planned extension](../../experiments/pacific-arrival-plan.md#after-an-empty-transfer-before-an-independent-coverage-extension)
to long encounters without sightings gave zero pairs on four more
dates. These checks do not replace the two reserved dates.

Codex designed the test, implemented it and ran the
[replay](../../experiments/README.md#pacific-arrival-test). A second
implementation from the FLACs independently reconstructed pulse
matches, histories and errors. It reproduced every file's retained
and pair counts and all four mean errors in both bands. A fresh
checkout and environment reproduced the original and extended runs.
The next useful sample needs synchronized locations or tags, with
two regular trains verified independently before scoring. A longer
recording alone does not establish that condition.
