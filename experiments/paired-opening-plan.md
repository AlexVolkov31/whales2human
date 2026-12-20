# Does an early second click predict another early second click?

[T02](../theories/current/shared-rhythm.md) · @vezmenov · exploratory · 2026-12-20

A coarse choice of opening could be shared even when predicting an
exact gap fails. At the **first click of B** predict whether B will
produce its second click within 180 ms, conditional on a marked
second click. I expect higher chances if A gave a second click within
180 ms too. This divides the two ranges in [W03](../discoveries/paired-starts.md).
Unlike [#5](https://github.com/DenisSergeevitch/whales2human/pull/5)
and [#8](https://github.com/DenisSergeevitch/whales2human/pull/8),
the listener has started. No alignment to B's second click. No
claim about how B chose to enter. The main rival is a shared rhythm
or situation persisting through many calls.

## Before scoring

- One view per [S01](../SOURCES.md#s01-dominica-dialogues) development
  date, tags 106a, 114b, 119b, 061b, 078a, 085a, 090a, withholding
  each entire date in turn. B is the wearer, A any other role. Fit
  once on the seven to score [Assayag et al.](https://doi.org/10.1080/09524622.2026.2684665)
  sw103a on April 12, 2016, and the 27 nonduplicate
  [S04](../SOURCES.md#s04-may-recordings) May 2018 sheets on two
  dates. Exclude unassigned sheets and the disputed 140b_27. Exclude
  disputed B credits matching another wearer's series in length
  and all gaps within 2 ms, with at least three gaps, same date.
  No spent launch dates. Prior exposure includes openings in these
  archives and timing and role tests in #5, #11, #19 and #58.
- In the same REC or sheet, require the immediately preceding start
  A 180–1,500 ms earlier. Count B once. Check tied/impossible starts,
  other marked clicks within 2 ms at A1, B1 and A2 if used, and
  B2 as an outcome guard. A is quick if a positive second interval
  endpoint by A1+180 ms is marked, otherwise late if a valid second
  click is eventually marked. Keep unknown continuations separate.
  The latter validation is retrospective. Do not equate missing marks
  with silence. Reject repeated first-two marks under a constant
  delay within 2 ms as an echo sensitivity. Recheck with ≥100 ms
  between A's classification deadline and B1.
- Logistic baseline at B1 knows start lag, counts of starts in the
  preceding 10 s before A, and the two most recent opening classes of
  B and of other voices started within 16 s before A. Use only
  completed earlier 180 ms windows at A1. Encode unknown separately
  and include seconds since last start per role capped at 16.
  Include class fraction on all eligible preceding openings with
  add-one smoothing per class over this 16 s window. Update adds
  only the new quick indicator. Raw indicators, numeric features
  standardized on training dates only, unpenalized intercept,
  sum log loss plus 2.5 times squared slopes. Compare repeating
  the last known B class with 75% confidence, 50% if missing.
- Score Brier error within each date then average dates equally.
  Report savings by date, exclusions, misses, deletion of a test day
  and refitting without the largest training date. Rotate the new
  class cyclically within each recording, refit both development and
  transfer forecasts, 999 draws, seed 223, upper tails with add-one.
  Candidate only with ≥.005 savings over baseline in each set,
  positive coefficient fitted on all development, better than
  repetition, positive after each deletion, on both sensitivities
  and on ≥5 development and ≥2 transfer dates, both tails ≤.05.
  Require ≥10 cases per date on five development and two transfer
  dates and ≥10 cases of each cue class per set. With support,
  nonpositive savings in either set fails. Other misses inconclusive.

## Additional recordings and an identity challenge

Use the [Gubnitsky et al.](https://doi.org/10.1038/s41598-025-97009-z)
team's [remote sheets](https://drive.google.com/drive/folders/1NJU28rnhKiCd9mpvk9QwfXN3_TN_geH9)
and [audio](https://drive.google.com/drive/folders/1RIA6S_0DYRkJsUUiu6bs8XOVEV4TL_Ha),
33 matched stems beginning CETI22 or CETI23, and separately the 17
[S05](../SOURCES.md#s05-birth-encounter) segments from July 8, 2023.
No known individual roles here. Do not use SegmentWhale as a persistent
identity. Treat 2022 and 2023 as two blocks in the remote archive,
without assuming any 2023 dates independent of each other or S05.
Prior inspection covers file headers, sample rows including first
and last times, label counts and six stereo clicks in CETI22-027.
The two channels there may be copies. S05 already used in launch work.

For a deliberately weaker anonymous check, refit the same models
on **all adjacent starts** of S01 development with role features
pooled into one history. Include same-role starts in training.
Apply without tuning to all adjacent starts in each external block,
never joining files. Show the same anonymous analysis on May, with
separate results for same-role and opposite-role pairs. Report an
acoustic audit on the remote cases using first-channel waveforms
around the marks. Check peak strength, similar within-series shapes
and dissimilar between-series shapes. Freeze thresholds before scores.
Use only for retrospective assessment. Interleaving and dissimilar
shapes may support two sound sources but cannot guarantee two whales.
No anonymous result can rescue failure in the tagged test.

Keep the data external. Verify key counts and scores by an independent
calculation. A stronger test needs simultaneous tags and a second-click
detector independent of the grouping. Replay from root with Python,
NumPy, SciPy, SoundFile and xlrd.

```sh
python3 -I experiments/paired_opening.py "$D" --details
```

## Implementation guard before forecasts

[#62](https://github.com/DenisSergeevitch/whales2human/pull/62).
Remote inventory has 1,184 rows and 6,221 click times. All first-sheet
rows have positive gaps. S05 has three rows with absent or zero
first gaps. Keep starts and stored positions, trim trailing zeros
only and never score those gaps. Use nanosecond rounding. Keep
same-recorder recording boundaries. On May include the launch
sheet list, with all simultaneous sheets available in the list
for the duplicate credit veto. Use Focal 0 as one pooled role, so
the May same-label comparison cannot itself establish identity.

The history includes one count, one recency and two pairs of quick
and unknown indicators per role, plus pooled smoothed prevalence
and the current start lag. Count prior starts even when the class
is unknown. For unknown past windows require both marks available
and unambiguous through A1 before using a class. Echo and extra
lead restrictions filter test predictions, without retraining.
Check 2 ms conflicts involving A1, A2 if quick, and B1 through B1,
then all nearby marks retrospectively to guard both endpoints.
The 180 ms rule does not require the exact time of a late second
mark. Use only labeled recordings for role-specific forecasts.

Audio audit, independent of how well the prediction works. Use the
first channel at 96 kHz. Around each of four marks, take the highest
0.25 ms RMS peak within 2 ms after 3–20 kHz filtering. Require
peak RMS ≥4 times the median local RMS over ±30 ms. Compare 1 ms
windows by maximum absolute normalized correlation with ±0.2 ms
alignment. Require both within-series correlations ≥.65 and all
four between-series values <.55. Also report how many accepted
pairs interleave within these two-click prefixes and how many have
nearly identical gaps. These are post-mark checks, never predictors.
They cannot independently establish an animal's identity. Use
the same input hashes on replay. Report the two anonymous models'
predictions separately from tagged results.

## After the first scores, before the anonymous controls

9ad3adb. Tagged development lost .004097, transfer saved .000627.
Only four development dates reached ten. Remote CETI22 lost .003764
and CETI23 saved .004278, shrinking to .000859 on 34 waveform
passes. Only one of those interleaved. The S05 gain was .000755.
In May the anonymous gain was larger for same-label neighbors than
for different labels, with just eight same-label cases. A shared
bout could make quick openings appear informative.

For each anonymous external block hold the S01 fits fixed and
compare to 999 within-file circular shifts of the cue in eligible
order, including zero, seed 224. Score both the whole block and
the prespecified acoustic subset using the same shifts of the
whole file. Give the range dropping each file, and compare the
prior instead of the current pair's cue within each file, wrapping
once. Remove nearly equal gaps as in the main test. Show the
waveform cases individually. These post hoc checks diagnose
dependence and weak separation. No changes to the main verdict.
