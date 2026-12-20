# Does one early second click predict another?

[T02](shared-rhythm.md) · [#62](https://github.com/DenisSergeevitch/whales2human/pull/62) · @vezmenov · 2026-12-20

**Inconclusive.** The forecast got worse on the development dates.
Of three transfer dates only May 23 supplied any cases where both
openings were quick. On recordings without identified roles the most
promising gain shrank fivefold after a waveform check.

## At the first click of the wearer

A begins a series 180–1,500 ms before the next start, B. Call an
opening quick if a second click follows within 180 ms. At B's
first click we know whether A crossed that threshold. Can we tell
if B will too? Use only marked second clicks. This tests an opening
already underway. It cannot explain the decision to enter or show
what the wearer heard. Compare [W03](../../discoveries/paired-starts.md),
[#5](https://github.com/DenisSergeevitch/whales2human/pull/5) and
[#61](https://github.com/DenisSergeevitch/whales2human/pull/61),
which asks about a change between intervals.

The baseline logistic forecast knows the time between starts and
the two roles' previous activity, opening classes and shared history
before A. Update with one bit about A's current opening. Lower
squared probability error (Brier score) is better. Fit on other
development dates, then on all seven to score the three transfer
dates. Give each date with cases equal weight. See the [plan and
exclusion rules](../../experiments/paired-opening-plan.md).

| Date | Quick B when A late | Quick B when A quick | Baseline | Updated |
| --- | ---: | ---: | ---: | ---: |
| 2014 Apr 16 | 0/1 | 2/3 | .041542 | .039890 |
| 2014 Apr 24 | — | — | — | — |
| 2014 Apr 29 | — | 0/1 | .049083 | .068221 |
| 2015 Mar 2 | 12/101 | 1/6 | .077400 | .084036 |
| 2015 Mar 19 | 0/12 | 0/2 | .009337 | .009385 |
| 2015 Mar 26 | 0/23 | 8/9 | .083176 | .086688 |
| 2015 Mar 31 | 0/15 | 1/1 | .067793 | .064696 |
| **Development** | **12/152** | **12/22** | **.054722** | **.058819** |
| 2016 Apr 12 | 0/8 | — | .002599 | .002371 |
| 2018 May 20 | 1/32 | 0/10 | .013210 | .014739 |
| 2018 May 23 | 0/22 | 3/3 | .040835 | .037653 |
| **Transfer** | **1/62** | **3/13** | **.018882** | **.018254** |

The pooled counts look compelling but the forecast needs to improve
on the same histories. On March 26 eight of nine quick cues preceded
a quick opening, yet adding A worsened this day's forecast. On May 20,
`sw140b_Coda_25` rows 2 → 3, 47 ms preceded 362 ms. The quick
forecast rose from .322 to .361 and hurt. On May 23,
`sw143a_Coda_5` rows 3 → 2, 103 ms preceded 128 ms. Raising the
forecast from .171 to .197 helped.

- Repeating B at 75% confidence (50% if unavailable) cost .123432
  and .080789. Both fitted models did better. The fitted cue slope
  on all development dates was +.261. The gain over the fitted
  baseline was **−.004097 and +.000627** vs the +.005 target.
- Dropping a scored date gave −.00525 to −.00109 and −.00065 to
  +.00171. The transfer sign flips without May 23. Refitting without
  March 2 gave −.00127 and +.00182. Within-recording rotations
  changed labels in 12 mixed recordings covering 71 pairs. The
  refitted upper tails were .968 and .265.
- Removing pairs with gaps within 2 ms of each other gave −.00435
  and +.00071. Requiring at least 100 ms from A's deadline to B
  gave −.00383 and +.00073. Only four development dates reached
  ten pairs, below the required five. Do not treat 174 adjacent
  pairs as 174 independent encounters.

## Selection

Use one [S01](../../SOURCES.md#s01-dominica-dialogues) view per
development date, [S19A](../../SOURCES.md#s19a-retagged-deployment)
for 103a and [S04](../../SOURCES.md#s04-may-recordings) for May.
A pools other sources. Exclude disputed wearer credits across tags.
The 27 launch sheets omit duplicate views. We additionally omitted
140b_27 and eight sheets with incomplete role coverage, 327 series
in all. The other 18 sheets supply 431 series.

| Step | Development | Transfer |
| --- | ---: | ---: |
| Recording IDs / sheets | 103 | 32 |
| Series / stored marks | 2,490 / 13,969 | 565 / 3,061 |
| Wearer starts | 961 | 295 |
| First in file | 50 | 21 |
| Outside lag | 694 | 197 |
| Role or disputed | 8 | 2 |
| Conflict through B1 | 16 | 0 |
| Missing valid second | 1 | 0 |
| Retrospective conflict | 18 | 0 |
| Scored | 174 | 75 |

These partial tables cannot establish silence. The start and class
are available only under correct annotation. Retrospective assignment,
shared context, echoes and missing continuations can bias selection.
No spent S01 dates were used. These tagged recordings have been used
for other forecasts.

## Additional recordings without identities

We hid roles even in training and used 536 adjacent pairs from S01.
Now the baseline pools all history. We did not fit on the following
archives. In May the gain was larger for the eight pairs with matching
focal labels (+.00817) than for the 107 with different labels (+.00062).
Two non-focal labels can still indicate different animals. This is a
check of specificity with very few same-label pairs.

| Sample | Series | Quick B after late A | After quick A | Baseline | Updated | Shift tail |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| CETI22 | 91 | 4/22 | 0/1 | .130318 | .134082 | 1.000 |
| CETI23 | 1,093 | 28/138 | 35/75 | .193298 | .189020 | .247 |
| Birth | 5,731 | 209/1,925 | 56/278 | .106163 | .105408 | .188 |

The first two rows are [33 additional recordings](../../SOURCES.md#s62r-remote-codas)
with 6,221 marked times. One CETI22 and 32 CETI23 files. Of 1,184
starts, exclude 33 first, 882 by lag and 33 for conflicts, leaving
236. In [S05](../../SOURCES.md#s05-birth-encounter), one 2023
encounter, the 17 segments contain 31,367 stored positions including
internal zeros. Remove 17 first, 3,291 by lag, 217 conflicts and
three invalid first intervals. No use of SegmentWhale for identity.
We do not know the number of independent 2023 encounters.

### Did the two series even sound different?

Using channel one, find peaks near A1, A2, B1 and B2. Require
consistent shapes within each series and dissimilar shapes across
them. The [thresholds](../../experiments/paired-opening-plan.md#implementation-guard-before-forecasts)
were set before scoring. The audit uses later clicks and is never
an input to the forecast.

- All 236 pairs cleared the local strength check. In CETI22, 21
  had similar shapes across series. Two passed and both were late
  twice. In CETI23, 24 had unstable shapes and 155 were too similar.
  **34 passed across nine files**. B was quick in 4/12 after quick
  A versus 6/22 after late A. Only CETI23-203 rows 17 → 16 had
  interleaved first-two prefixes among these 34, both gaps late.
  One pair had nearly equal gaps.
- The gain shrank from +.004278 to +.000859. [After scoring](../../experiments/paired-opening-plan.md#after-the-first-scores-before-the-anonymous-controls)
  we shifted the cue within each file with the fit held fixed.
  Using the previous cue instead saved .002342 on all CETI23 but
  lost .003778 on the 34. Random shifts matched or beat the gain
  with upper tail .519 on the 34. Removing each file gave +.00370
  to +.00552 overall and −.00251 to +.00236 on the 34. Excluding
  close gap matches left +.003538 and +.000883 respectively.
- Different shapes could reflect changing orientation or propagation.
  A selected pair can be the same animal twice. Neither these rows
  nor the birth annotations can establish a between-whale forecast.

Codex designed and ran the study. A separate table reader and BFGS
fit matched the 249 role-specific and 2,571 anonymous external
predictions within .000001, including 17 anonymous 103a checks
(.006971 → .006386 Brier) in the detailed output. An independent window correlation
calculation matched all 236 waveform decisions. A fresh checkout
and environment reproduced [both reports](../../experiments/README.md#paired-opening-test).
The next test needs paired tags, independently timed second clicks
and multiple dates with both opening classes.
