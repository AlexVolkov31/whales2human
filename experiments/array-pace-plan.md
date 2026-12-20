# Does one regular train's change of pace predict another's next gap?

@vezmenov · 2026-12-20 · exploratory · [T02](../theories/current/shared-rhythm.md)

Two regular, simultaneous sonar trains can vary with common activity,
or each may simply keep its own pace. If A is speeding up or slowing
down, I predict a smaller change of the same sign in B's next gap.
This tests timing at a receiver. It asks about individual pulses in long
trains in Norway, unlike the tagged social series in [#5](https://github.com/DenisSergeevitch/whales2human/pull/5),
[#11](https://github.com/DenisSergeevitch/whales2human/pull/11),
[#19](https://github.com/DenisSergeevitch/whales2human/pull/19) or
[#22](https://github.com/DenisSergeevitch/whales2human/pull/22).
[F01](../theories/failed/rapid-invitation.md) looked for sudden breaks
and alignment, including a contradiction across buoys on 2 January.
We exclude that date. Its other Norway excerpts are unspecified.

## Split before inspecting the audio

Use [WhaleSonic S09](../SOURCES.md#s09-whalesonic), 100 kHz,
all four channels of Rec-B with Rec-D for independent path checks.
Use the archive's recording overview (sperm whales reported from
the start or prominent). I have seen descriptions, metadata and
checksums, and extracted audio. No detections or outcomes examined.
No species or individual labels for these pulses. Use dates as groups.

- Development only on 2023-12-15 21:24:43 UTC, first 60 s initially,
  up to 5 minutes for method development, Rec-C also available.
- Reserve 2023-12-01 01:20:59, 2023-12-07 08:22:00,
  2023-12-24 23:05:40, 2024-01-01 17:01:42, 2024-01-11 08:00:48.
  Use the same length from the start on each date, fixed after
  development and before screening any reserve date. Never replace
  an empty date. Check availability and document missing channels.

## Test

1. Design a repeatable transient detector and assign paths using
   inter-hydrophone delays on each buoy from the signal itself.
   Require two distinct, sustained paths *before* prediction. Support
   each by matching its own history on another buoy. Reject likely
   duplicates, ambiguous assignments, repeated echoes and irregular
   trains. Count abstentions. No selection by the A to B timing change.
   Commit detection, assignment and timing tolerances after development
   and before scoring reserved dates. Freeze before scoring development
   too. If the assignment fails, document the gap or a counterexample.
2. At a B pulse after three regular gaps, use B's median of those
   three as the baseline. For A, take its latest completed gap less
   than one A period ago relative to its preceding three-gap median.
   Multiply B's forecast by 1 plus 0.1 times A's fractional change,
   clipped at ±0.20 before multiplication by 0.1. Use only pulses
   available before prediction including cross-buoy checks and a
   processing margin. Choose one A by history support, never by
   performance. Forecast one B return once. Test up to 1.5 s, abstain
   on missing or ambiguous follow-up. Count these separately.
3. Primary score is mean absolute error in milliseconds on the same
   returns, averaged equally by date. Compare the opposite sign,
   B's own latest change and rotating A changes among eligible
   events within date (999 draws, seed 23, add-one tail). Show misses,
   every date, removing each date and the effect of any single train.
   Examine cross-receiver order and shifts in case of a shared path.
   Independent recount of the decisive cases or calculation.
4. A candidate needs at least 20 returns on each of at least four
   reserved dates, ≥0.1 ms improvement on average, positive savings on
   each eligible date and after dropping any one, beating both rivals
   and rotation tail ≤.05. Nonpositive average gain with support retires
   this rule. Otherwise inconclusive. Keep coverage and path failures
   separate from evidence against a response.

Replay target with Python 3, h5py, NumPy and SciPy, original files
outside the checkout. Publish precise excerpts, hashes, implementation
and invocation. There is no way here to certify hearing, identity or
intent. Even an accurate forecast could follow shared foraging activity.

## Development screen and freeze before forecast scores

On 15 December, RMS peaks in 3–20 kHz with common waveforms across
the four hydrophones show several slowly varying delay vectors.
For peaks above five times the half-second block median with minimum
correlation .65, the norm of the four mean-centred delays had a median
19.10 samples on B and 19.24 on D. Some weaker copies are very close
in time. This inspection set detector parameters. No forecast scores.
The December 1 archive has no Tetra-B on D. Use Rec-A as witness on
that date only, before seeing detections. No change of date.

- Select RMS maxima (30 samples, ±5 ms local peak), ≥3.5 times
  preceding half-second median (updated each 50 ms). Estimate lags
  from 2.4 ms of waveform, ±32 samples. Require correlation ≥.60 on
  all three pairs with Tetra-A and centred lag norm 16 to 22 samples.
  Combine arrivals on the same path within 40 ms, earliest first.
  Require a unique recent path within 4 centred samples over 1.5 s.
  Start a new path if ambiguous. Use 10 ms processing delay.
- B has three prior intervals of .35–1.30 s within ±20% of their
  median. A has a similar three-interval history and a new interval
  within .35–1.30 s. Use latest on each path. Require A earlier than
  B by at least 10 ms and less than A's prior median period. Require
  ≥10 centred samples separation at both buoys. Reject pairs sharing
  three aligned pulses within 5 ms after a constant shift (possible
  echo). One A by most witness matches, then most recent.
- At forecast time (10 ms past B), associate previous arrivals to
  a single witness path with ≥3 matched pulses within ±4 ms of a
  consistent offset (≤.85 s). Require A's latest pulse also matched.
  Use only witness pulses through B. Reject competing paths or offsets.
  Check B's first following same-path pulse through 1.5 s at the
  witness too. Report unmatched returns separately from timing errors.
  No search for the pulse nearest the forecast. Compare a 10% adjustment
  using B's own latest fractional departure from its median too.
- Primary development minute only. Use three minutes from each reserved
  date for coverage if the method yields distinct paths. Apply identical
  one-minute windows, restarting history in each. Exclude last 2.4 s of
  anchors in each minute to allow witness follow-up. No other tuning.

## Forecast and replay details before first score

Use a single NumPy generator seed 23, independent circular draw for
each date and draw number. Preserve time order across minutes and
include zero shift. Score all dates with at least one usable forecast,
report empty dates and require four with ≥20 for support. When
applicable, withhold a return whose witness pulse was already present
by the forecast time, even if not used. Show losses and how often
a forecast was made without a verifiable next pulse. Shift controls
do not restore missing coverage. Drop each local path (either role)
within date to check influence.

## Development decision before reserved scores

At ed9f669, development verified 32 of 50 forecasts. MAE was
98.1641 ms for own median, 97.7827 with A, 99.7695 with the opposite
change, 93.1486 with the latest B change. Rotation tail .436. Gains
changed sign on path deletion. No tuning. Keep the four fixed
forecasts, all five reserved dates and the primary eligibility rule.
As a coverage diagnostic, also require all five A and four B pulses
matched at prediction time, a matching B anchor and no intervening
pulses on its witness path up to return. Show worst and best possible
mean gains if all unverifiable forecasts lost or gained the full size
of the proposed adjustment. Treat these as sensitivity bounds assuming
a gap exists, never impute a missing pulse as silence.

## After transfer, before diagnostics

f1d77cd gave 25 verifiable returns (4 on 1 December, 21 on
11 January), MAE 45.3401 → 45.9550 ms. Three dates gave zero.
A sorting bug used minute starts 0, 120, 60 in the rotation control
(tail .650) instead of chronological order. Correct that order, check
each individual forecast is unchanged and retain both tails.

Of 221 retained primary pulses at minute 120 s on 7 December, 161
started paths because multiple recent directions fit. The algorithm
keeps all old paths alive for 1.5 s, so ambiguity can perpetuate itself.
Run one post hoc diagnostic retiring all competing paths whenever a
new ambiguous path starts at either buoy. Keep every other rule and
show all dates. This sacrifices some good histories. It can also join
different sources. It cannot change the primary verdict or yield fresh
evidence. Retain the original path rule as default.

## Last path challenge, after reset

Chronological tail .691. The reset reduced ambiguous path starts
from 2,066 to 213 but gave the same 25 scored cases. Fourteen
of the 21 on 11 January involve one pair whose two between-buoy
offsets differ by ≤5 ms. Similar delays are possible for distinct
sources but give weaker separation evidence. Show the original score
excluding all pairs within 5 ms, including the number of cases that
also pass full witness coverage. No new eligibility for the main test.
