# Two apparent breaks depend on which pulse we count

[T02](shared-rhythm.md) · [#70](https://github.com/DenisSergeevitch/whales2human/pull/70) · @vezmenov · 2026-12-20

**Inconclusive.** Does a sudden rise in one train's received click
level predict another train losing pace? On December 19 the only
helpful rise preceded an apparent 1.50 s gap. All three bottom
sensors also recorded a plausible pulse inside that gap. Counting
it changes a small forecast gain to a loss. The same problem
occurred on December 21, after we fixed the waveform check.

## Decision at the receiver

Use [WhaleSonic S09](../../SOURCES.md#s09-whalesonic). A and B here
are sound paths on the A1, A2, A3 bottom triangle. We matched peaks
by repeated **pairs of relative delays** before considering the
rhythm. A physically plausible delay alone cannot identify a whale.
We rejected ambiguous ties, shared peaks, similar delay histories and
sequences consistent with a fixed shift. Moving echoes, missed
arrivals and other species remain plausible. The buoy log reports
sperm whales during the sampled periods but does not identify these
pulses. No species confirmation is available for the extra dates.

At 250 ms after B's reference pulse, require two regular four-pulse
histories. A's latest pulse must have arrived during B's last interval.
Predict a break if the next measured gap on B deviates by more than
10% from the median of B's three gaps. Verify only the first matched
return within two seconds, after the decision at the reference and
after A at all three sensors. No verified pulse means unknown behavior.

The baseline break probability starts at .10. Add .10 each for
recent unevenness, a weak B pulse and a busy reference channel.
Add another .10 if A rises ≥6 dB above its own previous three-pulse
median on at least two sensors. Compare the same adjustment for
B instead and for A one pulse earlier. These are fixed forecast
rules. The probability levels have no independent calibration.
See the [plan, detector and decisions](../../experiments/bottom-pressure-plan.md).

## Opportunities by date

One view per window, file times UTC. Regular B counts exclude the
file edge. Paths can be fragments. Peaks in the table are on A1
before matching. The [manifest](../../experiments/bottom-pressure.sha256)
identifies the ten files. December dates are in 2023, January in 2024.

| Window | min | Peaks | Repeated paths | Regular B | Forecasts | Verified | Rises verified |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Development Dec 29 | 10 | 973 | 71 | 99 | 0 | 0 | 0 |
| Transfer Dec 18 | 6 | 1,075 | 58 | 51 | 0 | 0 | 0 |
| Transfer Dec 19 | 5 | 2,019 | 175 | 147 | 32 | 27 | 3 |
| Transfer Dec 22 | 5 | 331 | 28 | 13 | 0 | 0 | 0 |
| Transfer Jan 4 | 7 | 1,076 | 62 | 1 | 0 | 0 | 0 |
| Same Dec 19, next file | 10 | 3,274 | 343 | 241 | 26 | 20 | 1 |
| Extra Dec 16 | 10 | 654 | 19 | 4 | 0 | 0 | 0 |
| Extra Dec 17 | 10 | 664 | 34 | 7 | 0 | 0 | 0 |
| Extra Dec 20 | 10 | 602 | 45 | 82 | 2 | 1 | 0 |
| Extra Dec 21 | 10 | 1,914 | 165 | 407 | 53 | 42 | 3 |

Development had no pairs, so no empirical break-rate comparison.
All five missing transfer returns were ordinary exposures. The
next file lost five and one was already underway. The extension
lost twelve. No confirmed rise was lost. Unresolved tracks can
disappear precisely when the next interval changes.

## How much did a rise help?

Brier error, lower is better. Each row is a separate recording
window. The extension was chosen **after** the original transfer.
No repeated window or colocated microphone adds an independent date.

| Window | Breaks after rise | Ordinary | Baseline | A rise | B rise | Earlier A |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Dec 19 22:00 file | 1/3 | 7/24 | .207778 | .206667 | .209630 | .211481 |
| Dec 19 22:10 file | 1/1 | 5/19 | .177000 | .170500 | .180500 | .170500 |
| Dec 20 22:00 file | — | 0/1 | .010000 | .010000 | .010000 | .010000 |
| Dec 21 22:00 file | 1/3 | 8/39 | .148095 | .147857 | .150476 | .146667 |

- Original transfer saved .001111 vs the .002 target. Only one
  date reached 20 cases and only three rises qualified, short of
  three dates and 15 rises. One minute had mixed labels. Rotating
  them within minute gave upper tail .415. Deleting a contributing
  path gave −.00467 to +.00385. Requiring all sensors to show a
  rise saved .00370. Dropping 1.8–2.2 period gaps saved .00125.
  At 422.39662 s and 579.64052 s a rise predicted more risk even
  though the next interval stayed within 10%.
- In the next ten minutes the only rise preceded a 479.84 ms gap
  vs 949.52 expected. Earlier A did equally well. Tail .190. No
  gain requiring all sensors. This is the same encounter.
- The four extra dates supplied two dates with any score. Their
  equal-date gain was .000119 with tail .438. Deleting either date
  gave zero or .000238. December 21 alone gave −.00119 requiring
  all sensors and −.00244 dropping doubled gaps. Deleting a path
  gave −.00286 to +.00611. Its earlier A forecast was better.
  All three rises fell on that date.

## A third sensor can hide an intermediate pulse

Why check? The only helpful original return was 2.229 periods,
just outside the doubled-gap exclusion. We therefore looked inside
**all** returns ≥1.6 periods using a shorter local maximum window
and lower threshold. On December 19 the looser search found
intermediate triples in all seven long gaps. Time-shifted searches
also found triples. Dropping all seven left a loss of .006.

We compared within-sensor waveforms against the B anchor, requiring
a match of at least .70 on two or more channels and both offsets
within .30 ms of the anchor. This [exploratory check](../../experiments/bottom-pressure-plan.md#timing-ambiguity-before-waveform-checks)
was chosen after seeing December 19 timing, before scoring the
additional dates. Here are the two disputed hits, seconds from the
start of each 22:00 file, gaps in ms.

| Date | B anchor | Median | Original gap | Candidate | Revised gap | Correlations 1 / 2 / 3 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Dec 19 | 575.76552 | 673.90 | 1,502.10 | 576.49962 | 734.10 | .884 / .794 / .521 |
| Dec 21 | 54.03580 | 863.24 | 1,751.68 | 54.91706 | 881.26 | .854 / .947 / .828 |

Both candidates have at most .12 ms change in either delay. Each
was above the primary threshold on sensor 3 (26.08× and 2.89×
background), but a stronger peak 22.46 or 8.92 ms later suppressed
it in the ±25 ms window. Neither candidate survives as a confirmed
triple in that original detector. Shifting the expected sensor 2
delay by ±20 or ±40 ms gave no triple meeting both checks on either
date. Some decoys did have high correlations, so shape alone would
be misleading.

The alternative uses the earliest such triple per long gap. Three
gaps qualified in the original window, one in the next and two on
December 21. **December 19 savings become −.00630 instead of
+.00111 and December 21 savings become −.00452 instead of +.00024.**
The shorter return in the next file is unchanged. We cannot be
certain which pulses came from B.

### Could another recorder decide?

We withheld the disputed December 19 pulse and matched four preceding
arrivals and the original return to simultaneous buoy records.
[None of four](../../experiments/bottom_buoys.py) passed. Rec-A had
competing alignments. Rec-B had a peak at the predicted time but
also in five of ten control windows. Rec-C and Rec-D had no five-pulse
alignment. The best shifts of −3.238 and −3.709 s on A and B are
inside loose travel limits. The fixed ±5 s search covers less than
the possible delay (allowances 7.30–7.46 s). This failure cannot
exclude an earlier pulse. We found no simultaneous buoy recording
listed for the December 21 example.

## What can be checked

Codex designed and ran the study. A separate direct-form filter and
time-domain peak and path search reproduced the reference counts,
opportunities and all scored comparisons in the ten windows.
Independent full-rate correlations confirmed the two critical pulse
triples. A fresh checkout and environment reproduced the [bottom
results](../../experiments/README.md#bottom-pressure-test).
The study uses different dates from [#29](https://github.com/DenisSergeevitch/whales2human/pull/29)
and the dated [F01](../failed/rapid-invitation.md#norway) example.
Other F01 windows are unspecified. Development overlaps the buoy
excerpt in [#68](https://github.com/DenisSergeevitch/whales2human/pull/68).

A useful next test needs continuous tracks from independently
localized sources, with a second observer marking weak and competing
pulses before seeing the forecast. This evidence establishes
sensitivity to detection, without assigning a recipient or an intent.
