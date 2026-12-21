# Reproduce the findings

Run from the root of a clone with **Python 3.11 or newer**. We used Python 3.12.4. Keep source material outside the checkout. The commands below use the original researchers' files or small summaries of our own decisions. The [source ledger](../SOURCES.md) identifies which is which.

## Start with one file

This reproduces the Dominica part of [W01](../discoveries/closing.md) and [F03](../theories/failed/one-click-left.md) from [Sharma et al.](../SOURCES.md#s01-dominica-dialogues). It needs no model, account or third-party Python package.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S01"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
python3 -I experiments/closing.py --dominica "$D/S01/sperm-whale-dialogues.csv"
```

Expect **115 eligible**, 41 without a forecast, **71/74** correct within two clicks. With close same-date comparisons, the result is 52/54 versus 32.67 expected. The exact one-click forecast gives 34/54 versus 7.83. Compare the [Pacific reversal](../theories/failed/one-click-left.md).

## Other recordings

Keep `D` set as above. Make a folder for each archive you choose. Pass one or more options to [closing.py](closing.py). For the CSV files it checks SHA-256 before reading. Preserve the original bytes and line endings.

| Option | File or directory under `$D` | Expected within two | Matched vs expected |
| --- | --- | ---: | ---: |
| `--pacific` | [S02](../SOURCES.md#s02-pacific-codas) `S02/pacific_coda_data.csv` | 268/285 | 123/129 vs 105.17 |
| `--galapagos` | [S03](../SOURCES.md#s03-galapagos-codas) `S03/codasp.galapagos.20260423.csv` | 10/13 | No matches |
| `--may` | [S04](../SOURCES.md#s04-may-recordings) `S04/` with the worksheets below | 4/4 | 2/2 vs 0 |
| `--birth` | [S05](../SOURCES.md#s05-birth-encounter) `S05/Haifa_annotations.csv` | 79/84 | 72/76 vs 42.17 |

Example after downloading the [main Pacific CSV](https://osf.io/download/9hwmj/?version=2) from the credited archive and placing it in `$D/S02`.

```sh
python3 -I experiments/closing.py --pacific "$D/S02/pacific_coda_data.csv"
```

For the optional May replay, use `xlrd==2.0.2` in a virtual environment. The first worksheet gives click arrival times from column five onward. The 27 files follow the pattern `sw140a_Coda_2.xls`.

- `sw140a` numbers 2, 3, 15, 16
- `sw140b` numbers 7, 8, 11, 12, 13, 14, 25, 27, 28, 30, 31, 33, 36, 38
- `sw143a` numbers 1 through 9

We omit `sw140b` numbers 19, 21 and 26 as overlapping views. The [input checksums](inputs.sha256) are relative to `$D` and cover all 27 spreadsheets, the five source CSVs and the 12 W02 tag files. The inventory also includes the retagged table and 2016 tag for [pitch motion](#pitch-motion). The scripts do not fetch or execute source code.

To compare checksums for the files you have, run this from the checkout on macOS or Linux. Change the source prefix to the collection you are checking.

```sh
grep '  S04/' experiments/inputs.sha256 | (cd "$D" && shasum -a 256 -c -)
```

## Moved-boundary replay (T03)

This is an exploratory sensitivity analysis of [W01](../discoveries/closing.md), implementing the frozen plan in [PR #107](https://github.com/DenisSergeevitch/whales2human/pull/107); the result is in [PR #167](https://github.com/DenisSergeevitch/whales2human/pull/167). It reuses the same S01 development encounters and the single S05 birth encounter, so it is **not biological replication**. The scripts use only the standard library and the tracked `closing.py`; raw CSVs remain outside the checkout. The S05 [Haifa annotation CSV](../SOURCES.md#s05-birth-encounter) must be downloaded manually from its credited source and hashed before use.

```sh
D="$HOME/whales2human-inputs"
python3 -I experiments/moved_boundary_independent.py --dominica "$D/S01/sperm-whale-dialogues.csv" --birth "$D/S05/Haifa_annotations.csv" --baseline-only
python3 -I experiments/moved_boundary_independent.py --dominica "$D/S01/sperm-whale-dialogues.csv" --birth "$D/S05/Haifa_annotations.csv" --details --sweep --deletions
python3 -I experiments/moved_boundary_check.py --dominica "$D/S01/sperm-whale-dialogues.csv" --birth "$D/S05/Haifa_annotations.csv"
python3 -I experiments/moved_boundary_independent.py --self-check
```

The unjoined baseline must match W01: Dominica **71/74**, **52/54 vs 32.67**, O−E **+19.33**; birth **79/84**, **72/76 vs 42.17**, O−E **+29.83**. At the frozen 600 ms threshold, joined O−E is **+18.33** (94.8% retained) for Dominica and **+24.00** (80.4%) for birth. Any-voice O−E is **+13.67** and **+18.67**, respectively. The score rule says `survives`, but the final verdict is **`no verdict`**: literal trigger-gap cuts abstain in **74/74** and **84/84** forecasts. A separate post-forecast control recovers **66/66** and **69/69**, but does not validate trigger-gap detection. Birth is one encounter and recording deletion gives **6/17** within-deletion retention ratios below 80% (minimum **65.0%**). The first half-launch threshold on the sweep grid is approximately **2.30 s** for Dominica and **1.55 s** for birth.

For S05, `SegmentWhale` is an **overlap index**, not a proven caller; any-voice joining is a sensitivity control, and a recurring number does not establish continuity of caller. The independent checker reproduces the full report, including coverage, short-call, planted-cut, hit-to-miss, deletion, sweep and verdict logic, without importing either project module. The [results record](moved-boundary-results.md#review-comparison) includes both implementations’ counts, all 18 changed cases and all 24 date/recording omissions with omitted-forecast counts. These are calculation checks on reused encounters, not independent biological replication or uncertainty intervals.

## Which recordings count

The [Dominica dialogue file](../SOURCES.md#s01-dominica-dialogues) has 13 dates. Its development dates are 2014-04-16, 2014-04-24, 2014-04-29, 2015-03-02, 2015-03-19, 2015-03-26 and 2015-03-31. The six remaining dates from 2015-04-01 onward have already been scored. [F04](../theories/failed/dive-state.md) preserves the result. They cannot provide another unseen test. Do not select settings on them.

One event can appear on multiple tags. W01 keeps the first view of equal-length Dominica or May sequences whose gaps differ by less than 2 ms on different recorders that day. A study assigning calls to wearers must instead exclude disputed credits. Never count multiple views as independent evidence. The dialogue table is a partial annotation. An empty interval cannot establish silence.

[T-207 · First interval and preceding wearer motion](translator/README.md) reproduces the date splits and conflicting assignments from S19A, S01 and S06. The already scored dates remain exploratory.

## Dive forecasts

[W02](../discoveries/dive.md) has two levels of reproduction.

```sh
python3 -I experiments/dive.py
```

The [45 derived events](dive-events.csv) have source row locators and three binary decisions. `fast` means the fifth click arrived under half a second from the first. `descending` means prior downward speed reached 0.9 m/s. `away` means at least 20 minutes to the next sustained visit to the top 10 m. This script recomputes **42 sound hits, 43 movement hits and 26.24 expected**. It counts every possible reassignment of fast labels within a tag and compares whole dates separately.

For the original sensor replay, download the 12 processed 2014 and 2015 `prh10.mat` files listed under S06 in [inputs.sha256](inputs.sha256) from [Jacobs et al.](../SOURCES.md#s06-depth-and-posture). Put them in `$D/S06`. Together they occupy about 577 MB. Install NumPy and SciPy in an isolated environment. The example also installs the optional May reader.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy scipy xlrd==2.0.2
.venv/bin/python -I experiments/dive.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
.venv/bin/python -I experiments/closing.py --may "$D/S04"
```

We ran the pressure replay with NumPy 2.4.6 and SciPy 1.15.3. It reconstructs the three decisions on all 45 original rows. It replaces the first pressure sample, stops before possible tag release, and requires complete coverage. This run keeps the sample fixed. It cannot test the original caller assignments or independently reselect the excursions. The medians in the report come from the original continuous-time analysis.

## Calibrate a rare-event decision rule

[F05 check and limits](listener-sensitivity.md) · [#140](https://github.com/DenisSergeevitch/whales2human/pull/140). Zero forecast Brier .03846 vs history .05165, missing both events. A separate four-day synthetic sign rule cannot pass.

```sh
python3 -I experiments/listener_sensitivity.py
```

## Listener depth

[F05](../theories/failed/fast-listener.md) uses the [S01](../SOURCES.md#s01-dominica-dialogues) dialogue CSV from [Start with one file](#start-with-one-file) and the [S06](../SOURCES.md#s06-depth-and-posture) v2 tag files from [Dive forecasts](#dive-forecasts). Download the listed files manually to the same external `D` directory. The listener script checks SHA-256 against [inputs.sha256](inputs.sha256). It reads eleven of the twelve sensor files. The third-ranked 078b contributes only to the annotation inventory. No manual row selection or audio interpretation is needed to reproduce these calculations.

From the root with those inputs, run the following in a fresh virtual environment. Tested with Python 3.14.8 on macOS.

```sh
python3 -m venv "$D/listener-env"
"$D/listener-env/bin/python" -m pip install numpy==2.5.5 scipy==1.18.1
"$D/listener-env/bin/python" -I experiments/listener.py "$D" --details
```

[listener.py](listener.py) prints exclusions and, with `--details`, the disposition of each non-focal opening, the two predictions and both error flags at 0.5. Row numbers include the header. `first` and `fifth` indicate the first failed motion check. Positive `delta_m` means deeper. The [plan](listener-plan.md) defines the ridge fits and date split. [Further controls](listener-checks.md) reuse these dates. Expect the following before the date deletion checks for each run.

| Run | Deeper / scored | Brier gain from adding fast |
| --- | ---: | ---: |
| Primary | 2/37 | −.00001585 |
| Allow underway | 14/77 | +.01454037 |
| Alternate view | 2/35 | +.00111044 |
| Alternate allowing underway | 14/73 | +.00050714 |
| Isolated | 1/32 | +.00123607 |
| Isolated allowing underway | 5/58 | +.01338635 |

For a direct spot check, take dialogue rows 420, 904 and 466 on `sw15_061bprh10.mat`. Set `i = floor(10 * (TsTo + ICI1 + ICI2 + ICI3 + ICI4))`. With zero-based indices, subtract the median of pressure samples `i-4` through `i` from the median of `i+196` through `i+200`. Expect **+3.4735, +5.2650 and −4.1724 m**, respectively. A separate local recount using sliding medians, direct timestamp searches and augmented least squares matched all six sets of rows, depth changes and forecasts at printed precision. This is a calculation check on the same data. The command above runs the published analysis only.

## Paired descent

[T01](../theories/current/paired-descent.md) uses the [plan](paired-descent-plan.md)
and [additional checks](paired-descent-checks.md). Follow [Start with one file](#start-with-one-file)
to set `D` and retrieve the [S01](../SOURCES.md#s01-dominica-dialogues) dialogue CSV.
From [Jacobs et al. v2](https://data.mendeley.com/datasets/msvscjgtfp/2)
([S06](../SOURCES.md#s06-depth-and-posture)), save six original files in
`$D/S06` outside the checkout. Use `sw14_119aprh10.mat`, `sw14_119bprh10.mat`,
`sw15_078aprh10.mat`, `sw15_078cprh10.mat`, `sw15_090aprh10.mat` and
`sw15_090bprh10.mat`. The script verifies every input against
[inputs.sha256](inputs.sha256). No manual pair selection. Tested on Python 3.13.1.

```sh
python3 -m venv "$D/paired-env"
"$D/paired-env/bin/python" -m pip install numpy==2.2.2 scipy==1.15.2
"$D/paired-env/bin/python" -I experiments/paired_descent.py "$D" --details
```

Expect 273 linked pairs, 97 after source checks, **0/1 fast and 0/5 slow**
eligible runs, no matched comparison. Without the onset gates expect
24/25 vs 4/72. Speed ten seconds earlier scores 97/97 on those broader
windows. Each detail row lists caller and listener tags, their S01 rows
(header is row one), tempo, selection, movement veto, run outcome and
depth (m), speed (m/s), pitch (degrees) for each tag at its first click.
Each section names its filter or time shift. A 0/0 means no opportunity.

The [coverage audit](paired-coverage-plan.md) and [sensor scan](paired-time-plan.md)
use the same files. We also verified this replay on Python 3.12.14,
NumPy 2.3.5 and SciPy 1.17.0.

```sh
python3 -IB experiments/paired_coverage.py "$D" --details
```

For each timing radius, `bracket 0` covers all 385 wearer openings.
`bracket 1` restricts the source to the span of matched starts. The
categories are original links kept, disputed credits or competing
clicks, a nearby start without a matching opening, and no nearby start.
At ±1 s expect 317 covered, 85 possibly clear and zero possible onsets.
In the separate motion scan `between` restricts the other tag to the
span of its matched starts. `inspect` lists the run start on that tag
and each inclusive interval of hypothetical first clicks in seconds
on both tag clocks. The source times use the rounded offset. Multiple
intervals may predict one run. These are targets for checking original
recordings. No sound is imputed.

## Descent reinforcement

[Descent reinforcement plan](reinforcement-plan.md) · [Results](../theories/current/descent-reinforcement.md) · [reinforcement_data.py](reinforcement_data.py) · [reinforcement_match.py](reinforcement_match.py) · [reinforcement_bounds.py](reinforcement_bounds.py) · [reinforcement_overlap.py](reinforcement_overlap.py) · [reinforcement.py](reinforcement.py) · [reinforcement_analogues.py](reinforcement_analogues.py) · [reinforcement_opposite.py](reinforcement_opposite.py) · [reinforcement_calibration.py](reinforcement_calibration.py) · [reinforcement_clock.py](reinforcement_clock.py) · [reinforcement_speed.py](reinforcement_speed.py). Use Python 3.13.5 from the root with an isolated standard-library environment. Keep the original bytes and check [source terms](../SOURCES.md) for S01 and S06 v2. Obtain the 12 S06 sensor files listed in [inputs.sha256](inputs.sha256) from [Jacobs et al. v2](https://doi.org/10.17632/msvscjgtfp.2) in data/S06. Retrieve individual numeric files or copy just those named members of the [archive](https://data.mendeley.com/public-api/zip/msvscjgtfp/download/2). Halt if a hash differs. Full refits can take hours.

```sh
python3 -I -m venv --without-pip .venv
mkdir -p data/S01 data/S06 output/descent
curl -q -fsSL --proto '=https' --max-filesize 10000000 'https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv' -o data/S01/sperm-whale-dialogues.csv
grep -E '  S01/sperm|  S06/' experiments/inputs.sha256 | (cd data && shasum -a 256 -c -)
.venv/bin/python -I experiments/reinforcement_match.py data > output/descent/matched.txt
.venv/bin/python -I experiments/reinforcement_bounds.py data > output/descent/bounds.txt
.venv/bin/python -I experiments/reinforcement_overlap.py data > output/descent/overlap.txt
.venv/bin/python -I experiments/reinforcement.py data > output/descent/forecast.txt
.venv/bin/python -I experiments/reinforcement_analogues.py data > output/descent/analogues.txt
.venv/bin/python -I experiments/reinforcement_opposite.py data output/descent > output/descent/opposite.txt
.venv/bin/python -I experiments/reinforcement_calibration.py data > output/descent/calibration.txt
.venv/bin/python -I experiments/reinforcement_clock.py data > output/descent/clocks.txt
.venv/bin/python -I experiments/reinforcement_clock.py data --mode 1 > output/descent/refractory.txt
.venv/bin/python -I experiments/reinforcement_clock.py data --mode 2 > output/descent/pause.txt
.venv/bin/python -I experiments/reinforcement_speed.py data > output/descent/speed.txt
```

Run in order. The opposite-direction check reads matched.txt and analogues.txt. Both simulation clocks read calibration.txt. In bounds.txt look for the two zero-shift primary fixed rows, with capacities 7 and 12. In overlap.txt the 200-sample horizon gives maxima of 2,757 and 3,389 tenths of a second for twenty anchors. The primary 0 row in forecast.txt has errors 8.92736 and 9.16498. Compare screen and clock rows for simulation counts. In speed.txt, score all 0 gives the four errors for click-five speed and bound all 0 gives the best hindsight correction. The plans linked in the results distinguish exploratory follow-ups and preserve the original criteria.

## One-minute departures

For [T01](../theories/current/one-minute-departure.md), follow the [frozen plan](recipient-plan.md). Prepare the S01 file as [above](#start-with-one-file). Download the `prh` files listed under S06 in the [W02](inputs.sha256) and [additional](recipient/inputs.sha256) manifests from [Jacobs et al., v2](../SOURCES.md#s06-depth-and-posture) into `$D/S06`. The primary and alternate runs read 11 W02 sensor files (all except 078b) and nine later files. For the call-first test, only `--extra` needs `sw16_103aprh10.mat`. The archive's **Download All** ZIP also works. Keep only the listed sensor files. The program checks hashes before parsing.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install numpy==2.4.6 scipy==1.15.3
.venv/bin/python -I experiments/recipient/forecast.py "$D" --details
```

To repeat the label checks and the separate date, use [S2B](../SOURCES.md#s2b-click-spectra) and [S19A](../SOURCES.md#s19a-retagged-deployment). To preserve existing replays, the folder names and command output still use `S13` and `S14` respectively. [Compare sources by version](source-audit.md).

```sh
mkdir -p "$D/S13" "$D/S14"
curl -fLsS https://osf.io/download/8jmp7/ -o "$D/S13/codamd.csv"
curl -fLsS https://osf.io/download/eqvt5/ -o "$D/S13/clickspec.csv"
F=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/01abf1bbd6724ede58e8ae8c6710c88385349aa2/dataset/$F" -o "$D/S14/$F"
.venv/bin/python -I experiments/recipient/forecast.py "$D" --labels
.venv/bin/python -I experiments/recipient/forecast.py "$D" --extra --details
```

Tested with Python 3.12.14. `--early-only` limits the main run to training. No manual alignment or selection is required. Read `TsTo` as tag-file seconds. Sample zero is time zero. Use a trailing five-sample median, pitch in degrees and the last available sample at each decision. Files ending in `prh13` actually report 12.5 Hz. The rest report 10 Hz. Keep the W02 release buffers where available. Elsewhere we can check finite coverage but cannot independently date tag release.

| Primary records | Marks | Codas | Wearer | Short | Conflict | Coverage lost | Too deep | Turning | Within 70 s | Kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Seven early dates | 12,868 | 2,288 | 796 | 271 | 127 | 0 | 803 | 158 | 107 | 26 |
| Six later dates | 3,290 | 592 | 149 | 3 | 41 | 0 | 355 | 23 | 15 | 6 |
| S19A extra date | 659 | 134 | 47 | 38 | 1 | 0 | 47 | 1 | 0 | 0 |

Read exclusions left to right. Marks count annotated clicks on the chosen recorder. `--details` gives each decision and reports both squared errors on the evaluation rows. Training counts by tag (fast/slower) are 106b 1/1, 114b 0/0, 119b 0/0, 061b 1/7, 078c 3/0, 085a 2/4, 090b 3/4. Expect the following later rows, all slower and all negative.

| Date | Tag | S01 rows | Maximum depths in the next minute (m) |
| --- | --- | --- | --- |
| 1 and 7 April 2015 | 091b, 097a | None | — |
| 10 April 2015 | 100b | 3011, 3043 | 2.692, 2.501 |
| 24 April 2016 | 115b | None | — |
| 12 May 2016 | 133b | 3700, 3744, 3766 | 1.334, 1.740, 2.438 |
| 13 May 2016 | 134a | 3803 | 2.126 |

Both primary Brier scores are **1/484**. For example all ten neighbors of row 3011 have outcome zero, so its smoothed probability is 0.5/11. Its opening was slow and its outcome zero. Both forecasts therefore lose (1/22)². See [the controls and six observations of two crossings](../theories/current/one-minute-departure.md). A separate calculation parsed times as rational numbers, used explicit rolling medians, tested every 10 s window and computed losses as fractions. It matched selection and scores in all variants. This verifies the calculation on the same records.

**Attribution checks.** In each date partition match S01 to S2B by exact tabulated duration and click count, unique on both sides. All 1,058 early and 238 later matches were role 1. In `--extra`, S01 and S19A agree on all 3,733 mutually unique tag/onset roles. The focal field is blank in 157 matches on 133b, including the three scored there. These checks use overlapping annotations. An offset-supported prefix that both tags credit to their wearer remains disputed (37 on 119b, 8 on 090b, 6 on 091b). Those role-1 rows cannot trigger a forecast. Cross-tag checks use the whole day retrospectively and never enter the predictor.

## Review windows

The [coverage audit](../theories/current/dive-windows.md) reuses the setup for [one-minute departures](#one-minute-departures). Use S01, S19A and **all 22** S06 files in the [W02](inputs.sha256) and [additional](recipient/inputs.sha256) lists, including 078b and 103a. S2B is only needed for the separate label audit. For the row-level comparison download @sliday's [S94 table](../SOURCES.md#s94-departure-keys) outside the checkout. The analysis runs offline.

```sh
O="$(mktemp -d)"
curl -fLsS https://raw.githubusercontent.com/sliday/whales2human/bde65b8804d73c7b022271f80384abaf8b9737cd/experiments/departure-events.csv -o "$O/events94.csv"
.venv/bin/python -IB experiments/recipient "$D" "$O/run" --events94 "$O/events94.csv"
cmp "$O/run/primary/windows.csv" experiments/recipient/windows.csv
```

The output directory must be new to protect any completed forms. Omit `--events94 "$O/events94.csv"` if the table is unavailable. This still checks the pinned digest of the 87 early keys. Only the full command compares the **174 fast flags** directly. Expect 54 shared exits among 55 early primary dives, **5 and 27 of 94** before and after, **11 and 21 of 81** up and down, and **1,075/2,673** complete prefixes versus 230.54 expected. `cmp` should print nothing.

- `summary.json` gives counts, controls and scores. In `primary/directions.csv`, find tag 061b samples 173569 and 110812. Compare `fast_other_before10` and `fast_other_before30` (S01 row numbers). Pairs read **before after** for time windows, **up down** for depth comparisons and equal budgets. A blank pair means the comparison was unavailable. `rule94` records our reconstruction, including on later dates. The published table has early keys only.
- `daily.csv` gives the per-date counts in the [report](../theories/current/dive-windows.md#what-a-click-first-search-can-cover). `exits.csv` and `excluded.csv` list sensor decisions. `target.csv` and `away20.csv` give later predictions. `yield.csv` reports time, prefixes and shifted expectations by tag. The alternate folder uses the first suffix instead of the last on each date. The extra date, 103a, goes in the later group for this audit only.

### Event and window rules

Use the [same clocks and trailing pressure filter](#one-minute-departures). Mark the first sample deeper than 10 m after at least `ceil(5 × fs)` consecutive samples at ≤10 m. Require finite pressure and pitch from −90 to +70 s, rounding to the preceding sample. Stop at the next such shallow run. Find the first sample at ≥30 m in the next 60 s with depth >20 m through the following 10 s. Count each excursion once per half-open minute on either side. All roles enter the broad count. The original forecast still requires another role, no conflicting mark, both motion checks and 70 s spacing.

Pair the last ≥30 m sample before a shallow return if the preceding 10 s stayed >20 m, return follows within 60 s, the two crossings are ≥120 s apart and both have full ±60 s coverage. Compare the 60 s after reaching 30 m going down to the 60 s before leaving it going up. Assign each one-second slice by median filtered depth. In each 10 m band from 30 to <90 m keep the same number of seconds on each side, using the smaller available count and starting nearest the crossing. Select seconds without reference to labels.

For the [index](recipient/windows.csv) take every covered exit, including misses. Merge touching or overlapping intervals [−90, +120) s per tag. Use the same rule with +30 s for the shorter schedule. File seconds start at zero. `check_tail=1` flags an interval beyond the last ≥30 s run at ≥10 m, a conservative cutoff tested separately. For each full prefix of duration *d*, sum `max(0, L − d) / T` over merged windows of length *L* on its tag of length *T*. This is the expected coverage under one uniform circular shift of the schedule per tag. Sum over prefixes. The shift preserves the time budget and window spacing. It cannot preserve unknown annotation effort.

### Movement control

Fit the first seven dates only. At 10 m take speed over 2, 5 and 10 s, depth range over 30 s and `log(1 + seconds shallow)` capped at 60 s before taking the log. Add mean pitch over the last second and its change from five seconds earlier. Repeat with both pitch features delayed 20 s. Standardize on training rows. Minimize weighted logistic loss plus half the sum of squared slopes, leaving the intercept free. Give every training date the same total weight with mean row weight one. Average Brier error within each later date, then over dates with eligible cases. For the secondary endpoint require 1,205 s of coverage and no five-second shallow visit starting before 1,200 s.

A separate local calculation using explicit sliding medians, rational timestamps and Newton updates matched all retained exits, temporal comparisons and depth matches on both panels. Its predicted probabilities differed by less than 3 × 10⁻⁹. The commands here run the published method. Both calculations use the same observations.

### Blind review

The broad index is for locating material. For a blinded check, the operator uses `primary/operator/cuts.csv` to extract **350** shuffled 70 s clips from separately obtained, synchronized sound. First verify tag attachment, recording gaps and the audio clock. Keep the operator key, tag names, side, times and earlier marks away from raters. Give each rater only ID-named clips and a copy of `primary/rater/review.csv`. No audio is included.

Enter space-separated fifth arrivals in seconds from clip start in `fifths_s`. Score only [5, 65) s. Mark `COMPLETE` only for a fully checked, usable minute. Leave that field of times empty for a checked minute with no detections. Use `PENDING`, `UNCLEAR` or `NO_AUDIO` with no times otherwise. Only complete pairs count. The key applies the depth masks to the central minute for the matched comparison.

```sh
P="$O/run/primary"
.venv/bin/python -IB experiments/recipient/review.py "$P/operator/key.csv" "$P/rater/review.csv"
```

On the pinned inputs the blank form should give **350 pending, zero completed pairs**. A minute can be scored even if a five-second handle falls before the file start or after its end. Skip only that review clip. A clip ending exactly at file end fits. The scorer leaves incomplete pairs out. Replace the second path with a completed copy to score it. The three comparisons read down before/after, up before/after and matched down/up, respectively.

### Audit missing annotations

The [audio audit](../theories/current/annotation-coverage.md) uses the 47 [WhAM placements](recipient/wham.csv) to check coverage. Follow [the two replay paths](recipient/README.md) to verify the unmarked ascents from the tables or rebuild the audio links from all 1,501 WAVs. The separate [56-clip operator list](recipient/blind-cuts.csv) requires continuous recordings for new ratings.

## Rebuild tagged paired starts

[W03 / W02 check and limits](source-replay.md) · [#139](https://github.com/DenisSergeevitch/whales2human/pull/139). 13/13 tagged pairs matched. On 45 fixed trips sound scored 42 vs 43 for movement, or 40 vs 41 excluding two disputed calls.

```sh
python3 -I experiments/source_replay.py "$D/S01/sperm-whale-dialogues.csv"
```

## Paired starts

```sh
python3 -I experiments/paired_starts.py
```

[W03](../discoveries/paired-starts.md) uses [19 derived opportunities](paired-starts.csv). The `earlier` and `later` columns refer to source row numbers or local reconstructed May tracks. `lag_ms` is the delay from the earlier to the later start. `margin_ms` subtracts the earlier voice's first gap from that delay. `both_split` records whether both new calls met the split-five definition.

The script rotates outcomes cyclically within each recording, preserving their order. Expect **3/4 versus 0/15**, a mean of 0.98 among the four under rotation, and **3/8** at 300 ms. The rotation replay takes the acoustic analysis as input. A new interpretation of the tracks should preserve the original scoring alongside the proposed change.

## Recipient pace

[T02 · next marked opening](../theories/failed/recipient-pace.md) tests the
[frozen forecast](recipient-pace-plan.md) and a later [hindsight bound](recipient-pace-check.md).
Use the external `D` and [S01 dialogue CSV](#start-with-one-file) above.
From [Jacobs et al., S06 v2](../SOURCES.md#s06-depth-and-posture) manually
download the `prh10.mat` files in [inputs.sha256](inputs.sha256) except
`sw15_078bprh10.mat` into `$D/S06/` with their original names. No audio or
manual event selection. [recipient_pace.py](recipient_pace.py) checks all 12
inputs before scoring. Tested on macOS with Python 3.14.11.

```sh
python3.14 -m venv "$D/pace-env"
"$D/pace-env/bin/python" -m pip install numpy==2.4.4 scipy==1.17.1
"$D/pace-env/bin/python" -I experiments/recipient_pace.py "$D" --details
```

Omit `--details` for just the counts and scores. With it, `cue` lines give
one disposition per incoming start. The tables identify previous, incoming
and next CSV rows (header = 1), arrival lag, interleaving flag, observed span,
both predictions and absolute errors in ms. For a hand check sum `ICI1` to
`ICI4` on rows 1759, 1760 and 1761: **1,178.30 / 171.20 / 1,178.43 ms**.
The first five arrivals use `TsTo` plus cumulative gaps. A competing click
must be on another row, within 2 ms and already marked at the cutoff; for
outcome quality include the 2 ms after target click five. Cross-tag disputes
are a retrospective source screen.

For activity count starts in the preceding 16 s of that exact `REC`. Use
only the immediately preceding spans for trend and other-voice history, with
missing flags for unavailable openings. Sensor sample `i = floor(10 × TsTo) − 10`
is zero based; take medians at `i−4…i` and `i−54…i−50`. Apply the release
cuts in [dive.py](dive.py). Fit on other dates only. The final `hindsight`
lines describe a separate calculation that uses outcomes.

| Run | Scored | Repeat / history / with cue, ms | Best common blend saving vs repeat, ms |
| --- | ---: | ---: | ---: |
| First instrument per date | 114 | 51.1192 / 99.8016 / 98.1129 | 0.7694 |
| Lag over 250 ms | 99 | 50.3745 / 97.9521 / 95.9743 | 0.5854 |
| No interleaving | 102 | 46.4781 / 93.6742 / 94.1644 | 1.0082 |
| Last instrument per date | 91 | 54.3801 / 118.8271 / 112.1562 | 1.8302 |

Expect **19/128** whole-date flips and **492/1,000** local rotations at least
as favorable, including the observation. A separate local check enumerated
consecutive wearer starts with decimal timestamps, solved augmented least
squares and bounded the blends by linear programming. All four row sets and
predictions agreed to printed precision. The command above reproduces the
published method; the second implementation was a calculation check on the
same recordings.

### Two tags and later dates

For the [follow-up](recipient-pace-transfer.md), keep that environment and
the S01 dialogue file. In `$D/S06/` include **all 12** S06 files in
[inputs.sha256](inputs.sha256) and the **ten additional** S06 files in
[recipient-pace.sha256](recipient-pace.sha256), from the same
[Jacobs et al. v2 archive](../SOURCES.md#s06-depth-and-posture). Use the
original names including `prh13` for `133b` and `134a`. Also fetch the
single [S19A table](../SOURCES.md#s19a-retagged-deployment) outside the checkout.
The [plan](recipient-pace-transfer.md), directory, option and output labels
retain the earlier name `S14` for this same file.

```sh
mkdir -p "$D/S14"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S14/dswp-2014-2016-retagged-maor-2025.csv"
"$D/pace-env/bin/python" -I experiments/recipient_pace.py "$D" --transfer --details
```

Fit once on the same 114 turns (cue coefficient **+0.053707**). The
six later S01 dates are already used; S19A `sw103a` is reported separately.
Use S19A roles for forecasting on that tag only. At 12.5 Hz, take six
samples ending at `floor(12.5 × (TsTo − lag))` for each lag of 1 and 6 s.
The additional sensor files have no release flag. We require finite data
and assume that the tag was still attached. We checked the following
values independently with decimal times and augmented least squares.

| Sample | Returns | Repeat / history / with cue, ms |
| --- | ---: | ---: |
| Later S01 | 24 | 18.3169 / 102.5896 / 95.3036 |
| Within those 24, two-tag candidates | 5 | 6.7564 / 181.2990 / 181.8061 |
| S19A `sw103a` (output `S14`) | 1 | 49.3361 / 78.3278 / 111.7538 |

For the [revised movement comparison](../theories/failed/recipient-pace.md#may-12-clock-check),
add `--s14-clock` to the transfer command. This requires the same files.
The 52 `clock` lines give REC, S01 and S19A line numbers and starts in
seconds. Check `Focal` against `Whale` on both S19A tags. Keep S01 roles
on `sw133a`; subtract **7,446.3355 s** for its 10 Hz sensor lookup only.
`motion` gives cue line, clock, depth, pitch and both changes. Expect
**18.3169 / 133.1726 / 128.1301** on the same 24. A separate calculation
translated all `sw133a` clicks to S19A time, rebuilt successive wearer
starts and matched the predictions and all five date omissions. Both
`133b` and `134a` already used their recorded 12.5 Hz rates.

`link` shows the three S01 lines and their matches as `line:role` or `-`.
For each anchored pair, `displaced` counts matches in bins −10 to −1 and
+1 to +10 seconds around the selected bin. Expect 6 linked cues on the
original dates and 10 later. Nine later triples reach `timing`. After
the margin in ms, read depth (m), pitch (radians) and their five-second
changes, first on the recipient tag, then on the other tag.

Hand check: subtract `TsTo` on lines 2797, 2798, 2799 from 2727, 2728,
2729 respectively. Remove the common 2,000 seconds and the differences
are 196.1, 201.1 and 196.2 ms. Interpolate the flanking differences at
2728 on the first clock; subtract that value from 201.1 to get **4.9131 ms**.
`positions_ms` repeats the subtraction at corresponding clicks 1–5. Only
position 1 controls inclusion. A separate local check searched the
four-dimensional gap vectors, solved for clock offset, drift and cue
margin as three simultaneous equations, and matched all 45 margins and
both sensor histories for each triple. See [interpretation and limits](../theories/failed/recipient-pace.md#can-we-check-who-made-all-three-calls).

## Split switch

[T02](../theories/current/split-switch.md) tests the tag wearer's next opening
after another role's fifth arrival. Reuse the S01 dialogue CSV downloaded in
[Start with one file](#start-with-one-file) and keep the source outside the
checkout. The scripts reject a changed checksum. Tested on Python 3.11.1
with NumPy 2.2.6, no manual annotations or other dependencies.

```sh
python3 -m venv "$D/split-env"
"$D/split-env/bin/python" -m pip install numpy==2.2.6
"$D/split-env/bin/python" -I experiments/split_switch.py "$D/S01/sperm-whale-dialogues.csv" --details --sensitivity
"$D/split-env/bin/python" -I experiments/split_switch_check.py "$D/S01/sperm-whale-dialogues.csv"
```

The [frozen primary plan](split-switch-plan.md) gives seven scored returns,
0/2 after split cues and 0/5 after other cues, equal-date Brier 0 vs 0.
The [broadened sensitivity](split-switch-sensitivity.md) gives 105 returns,
7/24 vs 10/81, Brier .07866787 history vs .07750676 with cue, sign-flip 42/128.
At a one-second margin the gain reverses to −.00272153. The separate
[post hoc count](../theories/current/split-switch.md#could-shifting-the-cue-produce-just-as-many-matches)
prints four blocks, 19 returns and 1 match vs 1.333333 under rotation.
Only one block can change that count. Of 270 offset combinations, 240
tie or beat it. The planned multi-date model rotation remains unavailable.
The independent checker reproduces both sets of triples and probabilities
using Decimal timestamps and an augmented least-squares design. It also
shifts the returns instead of the cues and combines the four frequency
tables. Expect `1 observed, 4/3 expected, 240/270 tied or higher`. The
checker verifies the overall mean from the split counts in each group.
Detailed case rows give source locators (header is row one), derived labels
and probabilities. Both tests are exploratory on reused dates.

With `--details`, the [timing audit](../theories/current/split-switch.md#had-the-return-already-started)
also prints excluded matches. The sole regular-to-split match with a split
cue was already underway (rows 1783/1784/1785, −568.770 ms). With any
valid prior, expect 23/30 vs 11/88 among returns already underway and
1/6 vs 5/12 in the next 250 ms. The checker recounts each band separately.
The scores above exclude both early groups.

### Prior motion and click order

The same detailed S01 command prints all 23 early matches. Read B4−A5 as
the time the second voice finished its first short gap minus the time of the
first voice's fifth click. Seven leads exceeded 2 ms, five of 15 after
screening. The checker recomputes signed margins using decimal prefix sums.

To add the [motion comparison](../theories/current/split-switch.md#does-prior-movement-explain-the-forecast-gain),
use Python 3.12 (tested with 3.12.16). Keep `D` as above. Retrieve the seven
`prh10.mat` files below from [Jacobs et al., S06 version 2](../SOURCES.md#s06-depth-and-posture).
The following uses the public **Download All** ZIP (about 3 GB) and extracts
only those files (about 328 MiB). Skip downloading and extracting if the
files already exist in `$D/S06`. Both programs check the [pinned hashes](inputs.sha256).

```sh
mkdir -p "$D/S06"
curl -fLsS https://data.mendeley.com/public-api/zip/msvscjgtfp/download/2 -o "$D/S06-v2.zip"
for tag in sw14_106a sw14_114b sw14_119a sw15_061b sw15_078a sw15_085a sw15_090b
do
    unzip -jn "$D/S06-v2.zip" "*/${tag}prh10.mat" -d "$D/S06"
done
python3 -m venv "$D/motion-env"
P="$D/motion-env/bin/python"
"$P" -m pip install numpy==2.3.5 scipy==1.17.0
"$P" -I experiments/split_switch.py "$D/S01/sperm-whale-dialogues.csv" --details --sensitivity --tags "$D/S06"
"$P" -I experiments/split_switch_check.py "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```

Expect 7/7 primary and 102/105 broader returns with coverage. For the 102,
motion-adjusted Brier is .07107497 vs .07200714. Excluding 22 triples with
competing marks or disputed history gives .08694207 vs .08698232. Read
`mark` as two CSV rows with near-coincident clicks and `history` as a flagged
earlier row. Compare the checker's `motion` and `adjusted-screened` lines by
prior, cue and target row. The last two columns are the paired probabilities.
The [primary plan](split-switch-plan.md) and [later checks](split-switch-sensitivity.md)
record what was known before each step.

## T-15 · Copy the early click count

Use the [S01 download above](#start-with-one-file), Python 3.11+ standard library only.

```sh
python3 -I experiments/count.py "$D/S01/sperm-whale-dialogues.csv" --rows
```

Expect `all 114 38 82 104 -22` (triples, disagreements, copy hits, own hits,
net) and `rotated mean hits: 61.0`. Omit `--rows` to skip the individual
forecasts. [Plan](count-plan.md) · [Failure and checks](../theories/failed/count-copy.md)

## Fourth click

[W04](../discoveries/fourth-click.md) comes with [counts by source and day](fourth-by-day.csv). Each row records the number of sharp and mild openings, the number in each group reaching seven, the matched subset and its reference. The reference is stored in sixths because a case can have one, two or three comparison calls. Divide the sum of `expected_sixths` by six.

```sh
python3 -I experiments/fourth.py
```

The four Caribbean groups give **51/107 versus 34/1,293**, with **48/99 versus 12 expected** after matching. The summary replay does not regenerate the original pairings or the reassignment of clicks hidden by overlap. Use [the selection rules](../discoveries/fourth-click.md) and [sources](../SOURCES.md) to challenge those steps.

## Fourth click and turns

[T-39 report](../theories/current/fourth-turn.md) · [Plan](bend-plan.md) · [Checks and timing of decisions](bend-audit.md) · [Replay](bend.py)

The file saved as `retag.csv` is the same [S19A](../SOURCES.md#s19a-retagged-deployment)
CSV used in [Entry and movement](#entry-and-movement). Both analyses
use sw103a. For the earlier dates T-39 uses sw119a and sw090a where
T-37 used sw119b and sw090b.

Keep all inputs outside the checkout. The commands below use the same
input directory as [Start with one file](#start-with-one-file). Tested with
CPython 3.12.13, NumPy 2.4.6 and SciPy 1.15.3.

```sh
mkdir -p "$HOME/whales2human-inputs/S01" "$HOME/whales2human-inputs/S06"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$HOME/whales2human-inputs/S01/sperm-whale-dialogues.csv"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$HOME/whales2human-inputs/retag.csv"
python3.12 -m venv "$HOME/whales2human-inputs/bend-env"
"$HOME/whales2human-inputs/bend-env/bin/python" -m pip install numpy==2.4.6 scipy==1.15.3
```

Manually download these eight original files from [Jacobs et al. v2](https://data.mendeley.com/datasets/msvscjgtfp/2)
into the S06 folder above. If using the full archive, extract just these
files without the enclosing directory. The script checks [SHA-256](inputs.sha256)
before reading. No manual annotation or matching is required.

- `sw14_106aprh10.mat`, `sw14_114bprh10.mat`, `sw14_119aprh10.mat`
- `sw15_061bprh10.mat`, `sw15_078aprh10.mat`, `sw15_085aprh10.mat`, `sw15_090aprh10.mat`
- `sw16_103aprh10.mat` for transfer

```sh
"$HOME/whales2human-inputs/bend-env/bin/python" -I experiments/bend.py "$HOME/whales2human-inputs" --transfer --events
```

Expect 633 development windows, equal-date mean absolute errors
4.410311°, 4.321174° and 4.403827° (baseline, added ratio, shifted ratio).
The 49 transfer windows give 3.837690°, 3.806647° and 3.810388°.
Omit `--events` for summaries or `--transfer` for development only.
Each detail row gives the [S19A](../SOURCES.md#s19a-retagged-deployment) CSV
line including header, log ratio, prior angle, quiet and isolation flags,
[S01](../SOURCES.md#s01-dominica-dialogues) agreement (dash when unavailable),
measured angle, three forecasts and two absolute errors. The last two
sections with squared log duration are a separate sensitivity check.
The 2016 date is now spent for this question.

For the [post hoc checks](../theories/current/fourth-turn.md#matching-within-recordings)
run the same command with `--controls` added to `--transfer --events`.
Expect 41 matched and 8 unmatched windows, with matched errors of
3.036597°, 3.134721° and 3.145680° for baseline, actual and substitute
ratios respectively. Each `Target` lists the S19A rows used as substitutes.
The original command and scores are unchanged.

## Recipient turns

[T-13](../theories/failed/recipient-turn.md) uses the [frozen plan](turn-plan.md)
and [follow-up checks](turn-checks.md). Get the S01 dialogue CSV as in
[Start with one file](#start-with-one-file). From the [S06 v2 archive](https://doi.org/10.17632/msvscjgtfp.2)
place the W02 `prh10.mat` files under `$D/S06`. The replay needs all except
`sw15_078bprh10.mat`. If using Download All, unzip outside the checkout
and place the eleven files directly in that folder. There is no need
to open the audio. The script checks [SHA-256](inputs.sha256) on each
input. There are no manual event selections.

Run from the repository root with Python 3.12 (tested on 3.12.13).

```sh
python3.12 -m venv "$D/turn-env"
"$D/turn-env/bin/python" -m pip install numpy==2.4.6 scipy==1.15.3
"$D/turn-env/bin/python" -I experiments/recipient_turn.py "$D" --details > "$D/turn.txt"
grep -E '^(Date means|Shift mean|Date jackknife|Slow larger)' "$D/turn.txt"
awk '$1 == "primary" && $11 > $10' "$D/turn.txt"
```

The last command lists the 141 cases where adding tempo increased absolute
error. Omit `--details` for summaries and matched pairs only. Expected
date-averaged errors in degrees, in output order, are as follows.

| Set | Forecasts | History | History and tempo | Saving |
| --- | ---: | ---: | ---: | ---: |
| Primary | 310 | 7.020983 | 7.261514 | −0.240531 |
| Settled, refit | 157 | 7.010718 | 6.551424 | +0.459294 |
| Alternate tags | 311 | 9.999844 | 10.197080 | −0.197237 |
| Mixed dates, added after scoring | 291 | 7.767547 | 7.645964 | +0.121583 |

The primary shift mean is −0.034193° with upper tail 0.993. The
delete-date jackknife SE is 0.393100°. Expect 8/16 larger turns after
the slow member of a local pair. The alternate run replaces 106a,
119a, 078a and 090a with 106b, 119b, 078c and 090b respectively.

Each detail line gives set, date, S01 row (header is row one), slow flag,
previous ten-second turn, turn since click one, observed next turn,
two forecasts, two absolute errors and a post hoc three-second pre-onset
angle. The last column played no part in selection or prediction.
For a direct check on row 1777 use the 085a file. At zero-based sample
`i`, average the ten vectors through `i` with components
`(cos(pitch) cos(head), cos(pitch) sin(head), sin(pitch))` in radians.
The angle between the averages at 93983 and 94083 is 100.802413°.
At 93948 and 93978, before the first click, it is 9.164939°.

As an independent arithmetic check, a separate local implementation
parsed the intervals as fractions, screened clicks by row ID, measured
angles with the cross product and dot product, and solved augmented
least squares with a free intercept. It agreed on all 310 primary row
IDs, tempo flags, measured turns, forecasts and errors to the six
decimals printed. The included [replay](recipient_turn.py) uses decimal
times, sorted click counts, normalized dot products and a ridge solve.
Both calculations reuse the published role assignments and recordings.

### Check the prior movement and the separate date

Keep the original inputs. Add [Jacobs et al.](../SOURCES.md#s06-depth-and-posture)
`sw16_103aprh10.mat` from the same archive to `$D/S06` and the
[S19A table from Assayag et al.](../SOURCES.md#s19a-retagged-deployment).
Both files use the [same names and checksums](inputs.sha256) as
[Fourth click and turns](#fourth-click-and-turns).

```sh
F=dswp-2014-2016-retagged-maor-2025.csv
test -f "$D/retag.csv" || curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$F" -o "$D/retag.csv"
"$D/turn-env/bin/python" -I experiments/recipient_turn.py "$D" --followup --details > "$D/followup.txt"
grep -E '^(Path >=|Strict without|Fast candidate|Locked by|Transfer |Offsets)' "$D/followup.txt"
```

In the extra output, `wearer` holds out each known wearer and `strict`
refits on the 120 cases that also passed the full path check. Expect
7.063876° vs 7.322409° and 4.394317° vs 4.319137° respectively. Each
`path` line gives date, S01 row, maximum separation between any two
axis estimates and the same quantity using only estimates before onset.
Of 157 paths, 37 spanned 10° and 35 did so before onset.

The `transfer` lines identify S19A rows and recording labels. Models
trained on the original 310 cases gave 5.426264° vs 6.059135°.
All 21 test labels were slow, so all 20 shifts tied. This 2016 date has
now been scored. A separate calculation used pairwise chord lengths
to check all 157 paths and augmented least squares to check all three
additional forecast tables. The values agreed to six decimal places.

## Sixth click

[T-38](../theories/failed/sixth-click.md) tests whether the preceding voice's sixth mark improves a probability forecast for the next voice. See the [plan and later checks](sixth-plan.md). From a clone, set `D` to an external input directory as [above](#start-with-one-file). Acquire the original files manually. [sixth.py](sixth.py) checks their [SHA-256 hashes](inputs.sha256).

- [S01](../SOURCES.md#s01-dominica-dialogues) at `$D/S01/sperm-whale-dialogues.csv` and all 27 listed [S04 worksheets](#other-recordings) in `$D/S04` for the main analysis.
- For `--movement`, the [S06](../SOURCES.md#s06-depth-and-posture) version 2 `prh10.mat` files for 106a, 114b, 119a, 061b, 078a, 085a and 090a in `$D/S06`. Keep the original names.
- For `--birth`, the [S05 CSV](../SOURCES.md#s05-birth-encounter) at `$D/S05/Haifa_annotations.csv`. The 17 segments constitute one encounter, already scored.

Tested with Python 3.12.14. From the repository root run

```sh
python3 -m venv "$D/sixth-env"
"$D/sixth-env/bin/python" -m pip install numpy==2.4.6 scipy==1.15.3 xlrd==2.0.2
"$D/sixth-env/bin/python" -I experiments/sixth.py "$D" --details --movement --birth
```

Each `total` gives pairs, dates, B sixths with and without A's sixth, then equal-date baseline error, augmented error and gain. The last two errors pool all pairs.

```text
total 346 9 20/57 37/289 0.12592253 0.12946091 -0.00353837 pooled 0.11227176 0.11342045
total 1338 1 14/144 85/1194 0.05385592 0.05383498 +0.00002094 pooled 0.05385592 0.05383498
```

Expect 20 paired sixths vs 20.80367 under local rotations. The movement audit leaves 342 pairs including May and gives +0.00016573. Use `--details` to trace each forecast by recording and source row (header is row 1), including binary marks, both probabilities, gain and flags for early availability, later coverage and nearby clicks. No manual scoring is required.

## Third click forecast

[T-88](../theories/failed/third-click.md) uses the [S01 file above](#start-with-one-file), checked by SHA-256. Use Python 3.11+ with the standard library. Run from the repository root, with `D` still set as above.

```sh
python3 -I experiments/third_click.py "$D/S01/sperm-whale-dialogues.csv" --cases
```

Expect **509** forecasts on seven dates. Average each date's absolute errors equally. History misses by **22.951 ms** and adjusting for the other voice by **25.502 ms**. The best single weight in hindsight saves **0.144491 ms**. The [plan](third-click-plan.md) fixes the comparison. [Additional checks](third-click-challenge.md) are exploratory.

The final CSV section gives every scored case. `p,a,b` are source row numbers counting the header as 1. Times there are microseconds. Add a quarter of `surprise_us` to `base_us` and compare with `actual_us`. The next two fields show absolute misses. `clear` flags the retrospective collision check. Omit `--cases` for totals only. No manual choices are needed to replay the annotations.

### Check the birth labels alone

Use only the [S05 CSV](#other-recordings), Python 3.11+ and the standard library. No other datasets, fitting or downloads required.

```sh
python3 -I experiments/birth_labels.py "$D/S05/Haifa_annotations.csv"
```

Expect `max inclusive matches 5731 of 5731` and two strict misses (rows 639, 4091). The [worked example](../theories/failed/third-click.md#a-reconstruction-with-the-label-column-hidden) explains why repeating numbers cannot verify a continuing voice. The transfer command below checks the effect on forecasts, including truncation at B2.

### Third click on four other dates

The [transfer](third-click-transfer-plan.md) needs the same S01 file plus the [27 S04 sheets and S05 CSV](#other-recordings), all outside the clone. Keep [S19A](../SOURCES.md#s19a-retagged-deployment) in the original replay folder `S88A`. This folder name predates the shared source ID adopted in [#37](https://github.com/DenisSergeevitch/whales2human/pull/37). For the optional waveform check, download the 13 FLACs in [this manifest](third-click-audio.sha256) from the [S04 audio folder](https://drive.google.com/drive/folders/1Q6jTnLI9OhtLmjRDMKodFG4sNUi2bCUE) into `$D/S04`. Keep the original bytes and filenames.

```sh
mkdir -p "$D/S88A"
f=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$f" -o "$D/S88A/$f"
python3 -m venv "$D/third-env"
P="$D/third-env/bin/python"
"$P" -m pip install xlrd==2.0.2 numpy==2.4.6 soundfile==0.13.1
"$P" -I experiments/third_click_transfer.py "$D" --audio --cases
```

Tested with Python 3.12.3. Without `--audio`, only xlrd is required. The inputs are checked against SHA-256. The original **750** annotation cases give **44.706 → 44.148 ms** against **41.873 ms** for repetition, and **29 of 84** waveform passes. The [label check](../theories/failed/third-click.md#why-we-withdrew-the-birth-encounter-as-a-listener-test) reproduces 640 of 644 birth forecasts from position after a reset and all 644 from timing and row order. With the birth set aside, the remaining 106 cases fall short of the required four dates. The recipient test is inconclusive.

With `--cases`, the final table gives the recording, row numbers, timings in microseconds and displaced cue where available. For May, rows refer to sheet one. The last 20 cases (`sw140a`) are the separate alternate view. They never enter the primary score or its rotation. `within` is the weakest within-call waveform correlation and `margin` is P–B similarity minus the larger of P–A and A–B. Blank cells mean no comparison. No manual reassignment of marks is required.

## Audit preliminary decisions at B1

[T02 check and limits](prefix-audit.md) · [#141](https://github.com/DenisSergeevitch/whales2human/pull/141). 194 candidates vs 174 scored pairs. All retained row IDs match #62.

```sh
python3 -I experiments/prefix_audit.py "$D"
```

## Ongoing trains

[T-11](../theories/failed/overlap.md) needs the [S01](../SOURCES.md#s01-dominica-dialogues) dialogue CSV from [Start with one file](#start-with-one-file), all 27 [S04](../SOURCES.md#s04-may-recordings) sheets and the [S05](../SOURCES.md#s05-birth-encounter) Haifa CSV from [Other recordings](#other-recordings) under the same external `D`. The script checks the launch hashes. With Python 3.11+ run from the root

```sh
python3 -m venv "$D/overlap-env"
"$D/overlap-env/bin/python" -m pip install xlrd==2.0.2
"$D/overlap-env/bin/python" -I experiments/overlap.py "$D" --details
```

[Plan and checks](overlap-plan.md). Expect 38 tagged pairs, 24 complete (12 vs 12 breaks) and 382 birth pairs, 181 complete (120 vs 125). Each `pair` line gives date, recording, recipient row, click number, entrant row, reference row, entrant lead in ms, exposed and reference outcomes, then the earlier check if possible. Rows include the header. One means a break. `end` and `conflict` are unknown. A separate local recount using full timestamp arrays and a direct match search agreed on all 420 pairs and their outcomes. No manual matching required.

## Paired orientation

For [T-90](../theories/failed/alignment.md), start with the [S01 CSV](#start-with-one-file)
and keep `D` set. From [Jacobs et al. v2](../SOURCES.md#s06-depth-and-posture)
place the six files ending in `prh10.mat` with prefixes `sw14_119a`,
`sw14_119b`, `sw15_078a`, `sw15_078c`, `sw15_090a` and `sw15_090b` in
`$D/S06`. For the separate stress test add
[`sw15_091aprh10.mat`](https://data.mendeley.com/datasets/msvscjgtfp/2/files/f002e98a-51bc-4a7e-adf4-414984bdb90b) and
[`sw15_091bprh10.mat`](https://data.mendeley.com/datasets/msvscjgtfp/2/files/d93e9108-2c46-4301-b5cc-4563c22951cf).
The script checks the development inputs against [inputs.sha256](inputs.sha256)
and the two April traces against [recipient-pace.sha256](recipient-pace.sha256).
Only `--audit` needs the [S19A table from Assayag et al.](../SOURCES.md#s19a-retagged-deployment).
It uses the same CSV directly under `$D` and the same
[checksum](paired-opening.sha256) as the [paired opening test](#paired-opening-test).

```sh
python3.12 -m venv "$D/axis-env"
P="$D/axis-env/bin/python"
"$P" -m pip install numpy==2.4.6 scipy==1.15.3
"$P" -I experiments/alignment.py "$D" --details
"$P" -I experiments/alignment.py "$D" --details --stress
F=dswp-2014-2016-retagged-maor-2025.csv
test -f "$D/$F" || curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$F" -o "$D/$F"
"$P" -I experiments/alignment.py "$D" --details --audit
```

Expect 66 forecasts with date-mean joint errors 8.11256° vs 8.58930°,
then 23 on the already used date with 5.91375° vs 6.20651°. Each detail
line gives date, A and B tags and S01 rows (header is row 1), initial
angle, pre-call closure, then five triples in degrees. The triples give
the outcome, history forecast, adjusted forecast and their respective
absolute errors. Within each triple read joint, B alone, A alone.

The audit adds 31 closures, 17 already closing and 8 with B turning away
from A's initial axis. Each `audit` row gives S01 rows, a flag for signs
preserved across nine perturbations, ranges of joint closure and B's
closure to A's initial and final axes, then the role check. Matched rows
include S19A locators, pulse medians and reference medians in ms. Four
cases pass the sign test and none of those also passes the pulse check.
No manual labels are needed.

## Recipient acceleration

[T-18](../theories/failed/acceleration.md) tests a [fixed increase](acceleration-plan.md)
in the forecast of movement by the whale wearing the tag. Use the
[S01 download above](#start-with-one-file) and seven [Jacobs et al. S06
version 2](../SOURCES.md#s06-depth-and-posture) files. In the archive's
Files list download these individual MATLAB files into `$D/S06`.
See [S18](../SOURCES.md#s18-tag-fields) for the acceleration fields.

```text
sw14_106aprh10.mat  sw14_114bprh10.mat  sw14_119aprh10.mat
sw15_061bprh10.mat  sw15_078aprh10.mat  sw15_085aprh10.mat  sw15_090aprh10.mat
```

From the repository root, with `D` set as above, use a clean Python 3.13
environment. Tested with 3.13.14. The [script](acceleration.py) checks all eight files against
[inputs.sha256](inputs.sha256). No manual event selection is required.

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install numpy==2.4.6 scipy==1.15.3
.venv/bin/python -I experiments/acceleration.py "$D" --events
```

Both comparisons use mean squared log error averaged equally across dates.

- **Fixed +25% adjustment, 64 fast openings.** The adjustment improved 26
  forecasts and worsened 38. Error rose from **0.399618** with prior movement
  and activity to **0.428788** with the adjustment.
- **Fitted effect, all 376 eligible cases.** The sensitivity analysis estimated
  the effect of a fast opening on the training dates and evaluated it on the
  held-out date in each fold. Error was **0.393783** at baseline and
  **0.393778** with the fitted effect.

The rotation upper tail for the fixed rule is **0.5086**. Two further rotations
challenge subsets on the same dates. Omit `--events` to hide the individual
rows. Each row gives the S01 locator (header is row one), fast status, absence
of nearby competing marks, whether all four gaps reach 15 ms, the recent to
earlier activity ratio, observed log activity, three log forecasts and gain.
Negative gain marks a loss. This reconstructs the test given the published
role labels, processed sensors and W02 release cutoffs.

## Partner rhythm change

[T-271](../theories/failed/partner-shape.md) tests whether the preceding
voice's change in gap shape helps after accounting for the recipient's
history, local activity and the current opening. Use [S01](#start-with-one-file)
and Python 3.12 with NumPy 2.3.5. Keep the output folder outside the repo.

```sh
python3 -IB experiments/test_partner_shape.py
python3 -IB experiments/partner_shape.py "$D/S01/sperm-whale-dialogues.csv" --out "$D/shape-results"
python3 -IB experiments/partner_shape_audit.py "$D/S01/sperm-whale-dialogues.csv"
```

For the original analysis, expect eight tests and 98 turns on seven dates. The average date MAE
increases from 0.097598 to 0.099592. See the [original plan](partner-shape-plan.md)
and [additional checks](partner-shape-audit.md). Keep row-level predictions private.

**Post-review [release check](../theories/failed/partner-shape.md#suspected-tag-release).** Add the pinned [S19A](../SOURCES.md#s19a-retagged-deployment) file as shown below.
Exclude codas ending at or after the suspected release time, then repeat
with a 30 s margin. Rebuild the sample and refit under each rule.
On 94 turns the equal-date gain is −0.002942 under both cutoffs.

```sh
mkdir -p "$D/S19A"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S19A/retagged.csv"
python3 -IB experiments/test_partner_shape_release.py
python3 -IB experiments/partner_shape_release.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/retagged.csv" > "$D/release271.json"
```

## Two-buoy pace test

[Plan](array-pace-plan.md) · [analysis](array_pace.py) · [result](../theories/current/array-pace.md).
Use [S09](../SOURCES.md#s09-whalesonic). Place the six original HDF5
files named in the [sample manifest](array-pace.sha256) in an external
directory `D`, or use the [optional range reader](array_download.py)
below with curl. It requests selected chunks from ETH, stores about
3.1 GB of decoded arrays outside the checkout and skips existing files.
The analysis validates every slice. Tested on Python 3.14.8.

```sh
python3 -m venv "$D/array-env"
P="$D/array-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 h5py==3.16.0
# Omit both download commands if using complete local HDF5 files.
"$P" -I experiments/array_download.py "$D"
"$P" -I experiments/array_download.py "$D" --transfer
"$P" -I experiments/array_pace.py "$D" --details
"$P" -I experiments/array_pace.py "$D" --transfer --details
"$P" -I experiments/array_pace.py "$D" --reset --details
"$P" -I experiments/array_pace.py "$D" --transfer --reset --details
```

Manifest keys are the recording stem, recorder, start second and length
in seconds. Hash the C-order little-endian float32 sample bytes, channel
order Tetra-A, B, C, Top under `recorders/Rec-*/channels`, 100 kHz,
before filtering and without an array header. Each `trial` line reports
date, minute start in seconds, two local path IDs, latest A, B anchor,
B return, two witness offsets, observed and baseline gaps, A and B
fractional changes, full witness flag and witness return. Times and
gaps after path IDs are sample indices or differences within the minute.
Offsets are witness minus primary, measured at latest A and estimated
from B history. Expect 32 development and 25 transfer cases, transfer
MAE 45.340 → 45.955 ms, rotation tail .691. The optional reset changes
coverage, leaving the same scored cases.

## T-21 · Audit role 1

Use the [S01 download above](#start-with-one-file). Standard library only;
tested with Python 3.13.5. Run from this checkout.

```sh
python3 -I experiments/role_audit.py "$D/S01/sperm-whale-dialogues.csv" --rows
```

Expect 225 strict links, 42 with two ones, and 126 nonoverlapping transitions.
Without `--rows` the summary still lists both disagreements. `link` gives
left and right CSV lines (header = 1), roles, right minus left start and
maximum gap error (both ms), and status. `turn` gives R (repeat) or S
(switch) per tag, first left/right lines then second left/right lines,
minimum clearance in ms and whether the stricter test applies. Turns use
the 1 ms primary linkage; a second linkage pass uses 0.5 ms.

Optional [T-15](https://github.com/DenisSergeevitch/whales2human/pull/15)
intersection: review the [pinned scorer](https://github.com/nickspopov/whales2human/blob/7912d4175244814326572c76462c05bc26717ee6/experiments/count.py)
first. Save it as `$D/count.py` outside this checkout, verify the SHA-256
below, then run:

```sh
(cd "$D" && echo 'cc295979f722d39c85ae2b876af4d8c91965dbfdcbace873414d59611f30d439  count.py' | shasum -a 256 -c -) &&
python3 -I "$D/count.py" "$D/S01/sperm-whale-dialogues.csv" --rows > "$D/count-rows.txt" &&
python3 -I experiments/role_audit.py "$D/S01/sperm-whale-dialogues.csv" --previous "$D/count-rows.txt"
```

Expect `T-15 rows, linked, double rows: 307 0 []`.
[Plan](role-audit-plan.md) · [Examples and limitations](../theories/failed/role-one.md)

## Source checks across branches

[T-109](source-audit.md) compares two or more local copies of `SOURCES.md` without running contributor code. [Replay the first 99 PR ledgers](source-audit.md#reproduce-the-snapshot) with Python 3.11+ and the [pinned versions](source-heads.tsv). Four proposed IDs have differing titles, and one file hash has nine ID labels.

## Recipient sex

[T-210 report](../theories/current/recipient-sex.md) · [plan and changes](recipient-sex-plan.md) ·
[forecasts](recipient_sex.py) · [independent calculation](recipient_sex_check.py)

Use an external directory `D` with [S01](../SOURCES.md#s01-dominica-dialogues)
and [S19A](../SOURCES.md#s19a-retagged-deployment) below. From the
[Jacobs et al. v2 archive](https://doi.org/10.17632/msvscjgtfp.2)
download just the following eight files into `$D/S06`. No WAVs needed.

- Development uses `sw14_119aprh10.mat`, `sw14_119bprh10.mat`,
  `sw15_078aprh10.mat`, `sw15_078cprh10.mat`, `sw15_090aprh10.mat`
  and `sw15_090bprh10.mat`.
- The separate [previously scored date](#which-recordings-count)
  uses `sw15_091aprh10.mat` and `sw15_091bprh10.mat`.

Run from the checkout. Tested with Python 3.14.6. The only manual
classification is the [fixed roster](recipient-sex-plan.md#before-scoring)
from [Tønnesen et al.](../SOURCES.md#s196t-tag-inventory).
The scorer checks the input hashes and the name, ID and date join.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S01" "$D/Assayag" "$D/S06"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/Assayag/roles.csv"
python3 -m venv "$D/sex-env"
P="$D/sex-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
"$P" -I experiments/recipient_sex.py "$D" --details > "$D/development.txt"
"$P" -I experiments/recipient_sex_check.py "$D" < "$D/development.txt"
"$P" -I experiments/recipient_sex.py "$D" --spent --details > "$D/april.txt"
"$P" -I experiments/recipient_sex_check.py "$D" --spent < "$D/april.txt"
```

Expect **62 pairs**, mean absolute error .351094 m from history (H),
.317583 using sex, .368701 updating everyone, .302958 for a flat
female weight. April 1 alone gives **22 pairs**, respectively 1.003994,
.821501, .821501 and .846713 m. On each run the `L>0` surface rule
matches every prediction using sex. The checker rebuilds the selected
pairs at the reported offsets and the eight predictions, donor depth
and observed value on each row to nine printed decimals.

`exclude` gives S01 lines in tag order, `case` gives caller then recipient
(header is line 1), pulse support, prior convergence flag, three-click
span in seconds, depths and saving in metres. Negative gain means a
miss versus H. D projects the caller's vertical change onto B, L projects
B's own change. The exact shift counts include the original arrangement.

## Vertical gap

[T-49 evidence](../theories/current/convergence.md) · [plan](convergence-plan.md) ·
[follow-up](convergence-checks.md) · [script](convergence.py)

Keep the [S01 CSV](#start-with-one-file) and the 12 S06 files in
[dive forecasts](#dive-forecasts) outside the checkout. Obtain the latter
manually from [Jacobs et al. v2](../SOURCES.md#s06-depth-and-posture).
The command below adds the [Assayag et al. role table](../SOURCES.md#s19a-retagged-deployment).
The script verifies all inputs. Tested with Python 3.12.16, NumPy 2.3.5
and SciPy 1.17.0.

```sh
D="$HOME/whales2human-inputs"
python3 -m venv "$D/gap-env"
"$D/gap-env/bin/python" -m pip install numpy==2.3.5 scipy==1.17.0
mkdir -p "$D/Assayag"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/Assayag/roles.csv"
"$D/gap-env/bin/python" -I experiments/convergence.py "$D" --details
```

Expect 263 links in the three supported offset bins, 127 forecasts
(35 fast), 0.670960 m mean absolute error from matched history,
0.647206 m with the fast adjustment and 0.445361 m from linear motion.
Of 140 local shifts, 38 do at least as well. Remove 19 March and
the primary saving changes from +0.023753 to −0.026870 m.
`--details` prints paired S01 rows (header 1), local roles, agreement
with both focal flags, tempo and overlap checks, prior closure,
current gap, observed closure, three forecasts and the saving in metres.
Negative savings are misses. Positive closure means a smaller gap.
It also shows which tag moved on the 15 fast pairs with one focal label.

## Entry and movement

[Plan](entry-motion-plan.md) · [analysis](entry_motion.py) · [results](../theories/current/entry-motion.md).
Keep `D` outside the checkout. Use the [S01 dialogues](#start-with-one-file).
From [S06 v2](../SOURCES.md#s06-depth-and-posture) put eight MAT files
in `$D/S06`. Their names are `sw14_106aprh10.mat` and the corresponding
files for 14_114b, 14_119b, 15_061b, 15_078a, 15_085a, 15_090b and
16_103a. Add the [S19A](../SOURCES.md#s19a-retagged-deployment) CSV.
Every input is SHA-256 checked. Tested on Python 3.14.8.

```sh
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/dswp-2014-2016-retagged-maor-2025.csv"
python3 -m venv "$D/motion-env"
"$D/motion-env/bin/python" -m pip install numpy==2.5.5 scipy==1.18.1
"$D/motion-env/bin/python" -I experiments/entry_motion.py "$D" --details
```

Expect 399 development and 15 transfer cases, savings −.004194
and +.007085, refitted rotation tails .881 and .033. The conditional
transfer tail is 2/10. Each `trial` line gives tag, REC, wearer and
other CSV rows (one-based with header), seconds since other start,
observed log movement, baseline, update and squared-error saving.
Offsets in samples label the earlier-motion and clock controls.

## Pulse spacing and turns

Start with the [two-recorder check](../discoveries/pulse-views.md).
Python 3.11+ and the [Assayag et al. annotations](../SOURCES.md#s19a-retagged-deployment)
are enough. This is the same S19A file as in [Entry and movement](#entry-and-movement).
Here its local name is `retagged/codas.csv`. The two-recorder check
verifies the S19A table directly. The turn forecast checks each file
it uses against the [launch checksums](inputs.sha256) and the
[two additional checksums](pulse_turn_5s.sha256) for the S19A table
and `S06/sw16_103aprh10.mat`. These additions leave the 12-tag
[convergence replay](convergence.py) unchanged.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/retagged" "$D/S01" "$D/S06"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/retagged/codas.csv"
python3 -I experiments/pulse_views.py "$D"
```

Expect 263 links and 183 usable pairs. Of 68 pairs with four non-focal
marks, 13 cross 0.20 ms on one recorder and zero on both. The script prints
every pair, then repeats the count at 1 ms, reverses the second recorder's
gap order as a decoy and checks the [selected example](../discoveries/pulse-views.md#a-pair-you-can-check-by-hand).
Row numbers in both scripts start at 2 for the first data row.

For the [five-second turn forecast](../theories/failed/pulse-turn-5s.md),
download these eight `prh10.mat` files from [Jacobs et al. v2](https://data.mendeley.com/datasets/msvscjgtfp/2)
into `$D/S06` (about 387 MiB). Alternatively choose **Download All** and
extract just these filenames into that folder. That archive also contains
unrelated audio. See [S06](../SOURCES.md#s06-depth-and-posture) for credit.

```text
sw14_106aprh10.mat  sw14_114bprh10.mat  sw14_119aprh10.mat
sw15_061bprh10.mat  sw15_078aprh10.mat  sw15_085aprh10.mat
sw15_090aprh10.mat  sw16_103aprh10.mat
```

The extra [S01](../SOURCES.md#s01-dominica-dialogues) agreement check uses
the same dialogue file as W01. From the root, keeping `D` as above, run
these commands (tested with Python 3.12.14).

```sh
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
python3 -m venv "$D/turn-env"
P="$D/turn-env/bin/python"
"$P" -m pip install numpy==2.3.5 scipy==1.17.0
"$P" -I experiments/pulse_turn_5s.py "$D" --audit --details > "$D/development.txt"
"$P" -I experiments/pulse_turn_5s.py "$D" --transfer --details > "$D/transfer.txt"
"$P" -I experiments/pulse_views.py "$D" --forecasts "$D/development.txt"
```

Expect 471 development decisions (0.30612979 → 0.30626067 mean squared
log error) and 22 on transfer (0.53740822 → 0.52352900). The transfer
date is spent. Exact rotation counts are 3/800 within segments and 8/180
when preserving speaker switches. The last command also identifies 43
matched pairs used on the first tag. All exclusions, forecasts and losses
are reproducible from the released tables and tag files. In the output,
`tick` is the zero-based 10 Hz sample, `prior5_deg` ends just before onset,
`prior1_deg` ends at issue and negative `gain` marks a worse forecast.

[Plan and decision history](pulse-turn-5s-plan.md) ·
[Forecast code](pulse_turn_5s.py) · [Matching code](pulse_views.py).
The underlying audio annotation and sensor calibration are taken as given.
A separate calculation using integer times, haversine angles and augmented
least squares reproduced all 493 selections and primary forecasts to the
printed precision. A distance matrix between opening gaps gave the same
183 pairs and pulse changes. These are arithmetic checks on the same data.

### Two wearers

For the [paired comparison](../theories/failed/pulse-turn-5s.md#two-wearers-and-the-same-calls)
add `sw14_119bprh10.mat`, `sw15_078bprh10.mat`, `sw15_078cprh10.mat`
and `sw15_090bprh10.mat` from the same [S06](../SOURCES.md#s06-depth-and-posture)
archive to `$D/S06`. Use the complete output of the matching script.

```sh
"$P" -I experiments/pulse_views.py "$D" --forecasts "$D/development.txt" > "$D/views.txt"
"$P" -I experiments/pulse_turn_5s.py "$D" --paired "$D/views.txt"
```

Of 68 pairs, expect 29 with both decisions and seven buffered disagreements
with angles printed, three of which had both decisions. Mean squared errors
for the difference between log turns are 0.86592338, 0.86232811 and
0.87446360 for baseline, own cue and exchanged cues respectively. The
independent calculation also reproduced the 29 selections, all three
residual differences before and after onset and the 14 angle comparisons.

## Pulse lag in synchronized audio

The two [audio checks](../discoveries/pulse-views.md#two-possible-delays-in-one-click)
can be run separately. Keep `D`, `P` and `retagged/codas.csv` from
[above](#pulse-spacing-and-turns). [Code](pulse_array.py) · [Plan, pilot
and correction](pulse-audio-plan.md). The script verifies SHA-256 of
the concatenated binary file digests in number order, separately for
the pilot, remaining audio and clip search.

**Can we recognize the 2014 calls?** The [S07 release](../SOURCES.md#s07-wham-clips)
contains 219 stereo 120 kHz clips at least a second long. Fetch just these.

```sh
mkdir -p "$D/S07"
rev=a2e5d6dd02fc60343e1288c33314e14e8b7aa5be
for i in $(seq 1204 1422); do
  curl -fLsS --retry 3 "https://huggingface.co/datasets/orrp/DSWP/resolve/$rev/$i.wav" -o "$D/S07/$i.wav" || break
done
"$P" -I experiments/pulse_array.py "$D" --clips
```

On each channel, seek peaks 12 ms apart at minimum and eight times the
median RMS over 0.2 ms after 2.5–20 kHz filtering. Align on every peak,
then seek all four later peaks of row 3554 or 3555 within 1 or 2 ms of
the predicted times. Expect zero matches in either order. A missed peak,
overlap or unavailable audio can all explain this. No deployment inferred.

**Can the same click favor different lags?** In [S06 v2](../SOURCES.md#s06-depth-and-posture)
choose **Download All** and save as `$D/jacobs.zip`. Extract the 30 WAV
files (5.15 GB). These are contiguous parts of one 2018 deployment.

```sh
unzip -j "$D/jacobs.zip" '*/mergedwav_master_1610883135_deployment1_file*.wav' -d "$D/S06"
"$P" -I experiments/pulse_array.py "$D" --details
"$P" -I experiments/pulse_array.py "$D" --reserve --details
```

Channels start at 1, samples at 0. The lead match uses only 200 samples.
Measure lags separately by absolute autocorrelation divided by energy.
Use the strongest delay in 1–7 ms. The [lock](pulse-audio-plan.md#lock-before-files-011030)
defines thresholds and eligibility. File 030 lasts 48 s. After correcting
that input check the first 19 evaluation files reproduced byte for byte.
Both sets are now spent. Absent count keys mean zero.

| Count | Pilot 001–010 | Evaluation 011–030 |
| --- | ---: | ---: |
| Channel 3 peaks → three-channel matches | 7,098 → 3,022 | 13,245 → 4,478 |
| Six-click groups → stable on channels 3 and 4 → also stable on 5 | 240 → 20 → 12 | 300 → 12 → 6 |
| Matches → groups with channel 4 one second late | 1,100 → 0 | 1,622 → 0 |
| Both peaks ≥0.10 → winners ≥0.30 ms apart | 922 → 203 | 1,110 → 278 |
| Winners within 0.10 ms vs one-click shift on common support | 533 vs 383 / 800 | 615 vs 421 / 929 |
| Mutual competing peaks → persist at +10 ms | 35 → 28 | 31 → 25 |
| Targets displaced −0.50 ms and +0.50 ms | 0/84 and 1/155 | 0/107 and 0/226 |

Files 023–030 contributed no groups. On evaluation the competing-peak
fraction exceeded the average of the displaced fractions by 11.15
percentage points, 9.84–12.06 after deleting any one file. Files are
dependent. A post-score control rotates channel 4 by one through five
clicks within each group. Among eligible shifted pairs the counts were
7/406, 5/427, 1/435, 3/410 and 7/405. On reference clicks eligible both
ways, aligned vs shifted counts were 15 vs 5 of 157, 14 vs 2 of 157,
13 vs 1 of 157, 18 vs 1 of 163 and 17 vs 2 of 159.

No stable group showed a change ≥0.20 ms on either primary channel at
+8 ms. At +10 ms the pilot had 20 stable groups and no such change.
Evaluation had 12 stable groups, seven stable on all three, with one
split in file 013 at sample 8881178. The absolute changes were 0.108,
0.372 and 0.260 ms. Click four at sample 9341307 on channel 3 changed
winner from 724 to 818 samples. The two strengths went from
0.1167445 vs 0.1162709 to 0.1162043 vs 0.1167413. This reduced the
last triple's range from 104 to 45 samples, crossing the 0.30 ms limit.
A second implementation using direct-form filtering and time-domain
products reproduced the evaluation counts and all 25 persistent locators.

## First arrivals and pulse spacing

[Results and exact replay](pulse-path.md#replay) · [Plans and failures](pulse-path-plan.md)
· [T-85 measurement question](../discoveries/pulse-views.md#could-a-reflection-change-the-measured-gap)

Three [S09](../SOURCES.md#s09-whalesonic) tests use 40 three-minute
buoy slices. [Fixed reflection](pulse_path.py) lost to unchanged timing
on five dates. [First direction](pulse_direction.py) improved mean
similarity by .039 on eight qualifying dates, below the .050 target.
[Forecast before any repeat](pulse_early.py) had only one qualifying
date out of six. Its optional challenge gives a common gap either sign
and finer time resolution. Run the stages separately or together.

## Pitch delay

[T-132 result](../theories/failed/pitch-delay.md) · [Plan and checks](pitch-delay-plan.md)
· [Script](pitch_delay.py). Tested with Python 3.14.7 on macOS.
The synthetic counterexample needs no whale data.

```sh
D="$(mktemp -d)"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.3 scipy==1.18.1
"$P" -I experiments/pitch_delay.py --synthetic
```

At .18 Hz with zero true delay, the delayed template wins **360/360**
times under the .20 Hz lower limit and **0/360** under .15 Hz.
At .30 Hz both choose the correct timing for all phases in both conditions.

Use [S19A](../SOURCES.md#s19a-retagged-deployment) for arrival times
and [S06 v2](../SOURCES.md#s06-depth-and-posture) for pitch and pressure.
Download the eight indicated MAT files individually into D or use the
full archive below (about 3 GB). The script checks SHA-256 against
[inputs.sha256](inputs.sha256) and the two T-37 hashes for S19A and
103a. No manual matching or audio interpretation required.

```sh
curl -fsSL --retry 2 'https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv' -o "$D/calls.csv"
# Skip these archive steps if you already have the eight files.
curl -fsSL --retry 2 'https://data.mendeley.com/public-api/zip/msvscjgtfp/download/2' -o "$D/jacobs.zip"
for tag in 14_106a 14_114b 14_119b 15_061b 15_078a 15_085a 15_090b 16_103a; do
    unzip -jn "$D/jacobs.zip" "*/sw${tag}prh10.mat" -d "$D"
done
"$P" -I experiments/pitch_delay.py "$D" --details
"$P" -I experiments/pitch_delay.py "$D" --transfer --details
```

Omit `--details` for summaries. Expect 90/213 delay wins, correlation
.350118 → .349820, 52 matched pairs, 18 two-tag cases and 65/128 sign
flips. Transfer alone gives 14/23, .388356 → .401037, no matches.
The wider grid gives gains of −.085631 and −.092117. Both sets are used.

Each `event` gives tag, CSV row (header = 1), last pre-arrival sample
(zero-based), frequency, reference sample or dash, isolation and pulse
flags, ordinary and delayed correlations, then gains on the actual,
earlier, artificially shifted and reference windows. Last are extended
frequency and gain. `skip` gives the first failed screen. `link` gives
the other tag, offset shift in seconds (0 or 30) and the two CSV rows.
For row 3634 expect k=16982, reference 16000, .20 → .18 Hz and
+.715189 → −.011540 gain.

A separate Codex implementation used decimal times, direct scans,
least squares at each frequency and a different time origin. It
recovered all 236 forecast anchors, 52 control indices, two-tag
counts, synthetic wins and primary correlations within 10⁻⁹. It caught
three exactly .10 ms ties in the extra pulse screen. The
[decision log](pitch-delay-plan.md) preserves the initial result.
This checks the same measurements. The published commands run one implementation.

## Vertical array

[Plan](vertical-plan.md) · [detector](vertical.py) · [independent check](vertical_check.py) · [result](../theories/failed/vertical-order.md).
Download the `mergedwav` files from [S06 v2](../SOURCES.md#s06-depth-and-posture)
into an external directory `D` with the [original names](vertical.sha256).
The scripts check SHA-256 before opening audio. File 005 alone suffices
for the short check. All 30 take about 5.15 GB. Tested on Python 3.14.8.

```sh
python3 -m venv "$D/vertical-env"
P="$D/vertical-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
"$P" -I experiments/vertical_check.py "$D" --file 5
"$P" -I experiments/vertical.py "$D" --file 5 --details
# Full deployment
"$P" -I experiments/vertical.py "$D" --details
"$P" -I experiments/vertical_check.py "$D"
"$P" -I experiments/vertical.py "$D" --details --without-geometry
"$P" -m experiments.vertical_speed "$D"
```

The [speed check](vertical_speed.py) repeats detection and tests all
2,699 matches at four assumed speeds. Expect 505, 878, 1,230 and
1,432 geometry exclusions with 1 ms slack. The original 1,536 m/s
benchmark comes from the paper’s sediment model.

Expect file 005 span 59.6701 ms at full rate, 59.6667 ms in the
detector. Full run 28 files with channel 2 zero, 2,699 matches, 1,432
geometry vetoes, one series, no pair. Ignoring geometry gives eight
series, still no eligible pair. Peak indices and lag vectors in
`train`, `wide` and `strong` rows are zero-based 72 kHz samples within
file, channels 1, 3, 4, 5 relative to 3. The next entries are signs
for 1, 4 and 5, minimum absolute correlation, largest absolute rival
and span in milliseconds. Use `--file` only for individual checks.
Rotations are informative only with at least two eligible series.

## Pacific arrival test

[Plan](pacific-arrival-plan.md) · [analysis](pacific_arrival.py) · [results](../theories/current/pacific-arrival.md).
Use [S08](../SOURCES.md#s08-hawaiian-array). Set `D` to an empty
directory outside this checkout. The sample uses about 5.2 GiB.
Python 3.14.8, libsndfile 1.2.2. The script checks the FLAC hashes.

```sh
python3 -m venv "$D/pacific-env"
P="$D/pacific-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0
while read -r hash file; do
  curl -fLsS "https://storage.googleapis.com/noaa-pifsc-bioacoustic/${file%%_*}_FLAC/$file" -o "$D/$file" || exit 1
done < experiments/pacific-arrival.sha256
"$P" -I experiments/pacific_arrival.py "$D" --details
"$P" -I experiments/pacific_arrival.py "$D" --transfer --details
"$P" -I experiments/pacific_arrival.py "$D" --extra --details
"$P" -I experiments/pacific_arrival.py "$D" --reverse --details
"$P" -I experiments/pacific_arrival.py "$D" --reverse --transfer --details
```

For manual sample auditing, look up species 46 in Species_Lookup,
match the planned detections in 1705_OdontoceteDetections and
1706_OdontocetesDetections to the respective VisualSightings and
Array sheets in the [workbook](../SOURCES.md#s08-hawaiian-array).
No manual click labels needed. Times in trial rows are 100 kHz ticks
from file start. Columns give file, condition, A and B path IDs,
latest A and B, median gap of B, projected B minus projected A,
last B gap, observed gap, possible masking, then alternative
separation and observed gap at the opposite end of the array.
Expect 72 pairs, four close forecasts at 26.455 ms MAE before and
after shifting, 26/30 wider forecasts scored. Zero pairs on the other
dates or with reversed channels.
## Matched replies

[The matched-reply test](../theories/failed/matched-reply.md) uses the [S01](../SOURCES.md#s01-dominica-dialogues) dialogue CSV from [Start with one file](#start-with-one-file) and the [S05](../SOURCES.md#s05-birth-encounter) Haifa CSV from [Other recordings](#other-recordings) under the same external `D`. It needs only the Python 3.11+ standard library and checks the launch hashes. The [plan](continuation-plan.md) was committed before scoring.

```sh
python3 -I experiments/continuation.py "$D" --transfer
python3 -I experiments/continuation.py "$D" --count-only --transfer
python3 -I experiments/continuation_s05_labels.py "$D"
```

Expect 466 development opportunities: 192/243 continuations after a match vs 180/223 after a mismatch, with a stratified difference of −0.0512. The mean leave-one-date-out gain is −0.00583 bits (2/5 dates positive). Placebo subset 243: real +0.01229 vs placebo +0.01009. The `omit-date refit` lines drop each scored date from the data and rerun leave-one-date-out: primary −0.00438 without 2015-03-02 (3/4 positive) and −0.00413 to −0.00867 without any other date; placebo subset without 2015-03-02 real −0.01456, placebo −0.04717. The earlier version printed `omit-one` values (−0.00065 without 2015-03-02) that only removed that date's test score while keeping it in training. With `--transfer`, S05 gives 856 opportunities (339/515 vs 202/341), gain −0.00073 bits, pooled difference +0.0659 and a risk difference stratified by segment (`Recording`) of +0.0332. The earlier version of the script stratified S05 by its single date, so its `MH risk difference` line printed the pooled +0.0659; the +0.033 by segment on the result page was not reproduced by the documented command until this correction. The later S01 dates give 116 (68/74 vs 36/42), gain −0.00233. Post hoc, after review: no source documents exhaustive annotation of B, so `coverage bounds` lines treat `y = 0` as unknown. Development: unknown 51 + 43, stratified −0.0512 if unannotated = silent, worst-case bounds −0.2287 to +0.1775, sign reversed by a 6.2 % relative annotation shortfall in the match arm. S05 by segment: +0.0332, bounds −0.3539 to +0.3870, 5.2 %. Later dates: +0.0458, bounds −0.0990 to +0.1448, 8.9 %. With `--count-only`: development −0.0430, −0.2260 to +0.1830, 5.3 %. The frozen-rule numbers above assume unannotated = silent. `--details` prints one `op` line per opportunity: date, recording, row of A's coda (with the header), match, placebo match and whether B continued. A separate SQLite recount reproduced all 466 development rows and both transfer tables. No manual steps. **Correction after the plan (review):** S05 `SegmentWhale` labels are overlap order, not callers ([#159](https://github.com/DenisSergeevitch/whales2human/pull/159), [#149](https://github.com/DenisSergeevitch/whales2human/pull/149), [#167](https://github.com/DenisSergeevitch/whales2human/pull/167)). In all 856 S05 opportunities B is label 2 or higher and its coda overlapped (or, in one case, tied at 1 ns with) an earlier coda; A is label 1 in 855. The S05 lines (339/515 vs 202/341, +0.0659, +0.0332, −0.3539 to +0.3870, −0.00073 bits) therefore do not measure continuation and are withdrawn as recipient evidence. The command still prints them; read them as an annotation check only. The post hoc `continuation_s05_labels.py` line should read `n 856`, `B label >= 2` 856, `A label 1` 855 and 856 with B starting while an earlier coda was active (1 ns ties). See [Why S05 was withdrawn](../theories/failed/matched-reply.md#why-s05-was-withdrawn-correction-after-the-plan).

## Sparring tempo

[T-137](../theories/failed/sparring-tempo.md) · [Plan and calibration](sparring-tempo-plan.md).
Put the [S130](../SOURCES.md#s130-mauritius-sparring) article in an
external D. Tested with Python 3.14.8. The analysis verifies the PDF
hash and all eight counts. No figures are saved or edited.

```sh
PDF="$D/berkenbaum-v1.pdf"
curl -fLsS https://arxiv.org/pdf/2609.12593 -o "$PDF"
python3 -m venv "$D/spar-env"
P="$D/spar-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 pypdf==7.4.2
"$P" -I experiments/sparring_tempo.py "$PDF" --details
```

For the [review](https://github.com/DenisSergeevitch/whales2human/pull/137#pullrequestreview-6431635585) discrepancy run
`"$P" experiments/sparring_boundary.py "$PDF"` from the same directory.
Expect Ali 44 excluded at 606.697 ms. Adding that case alone gives
18.474 → 18.932 ms. This uses only the PDF and reviewer aggregates.

Optional comparison if the [validated table](https://sabiod.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/01_data/20230504_085452_validated_clicks.csv)
is accessible. Filter to scene 8, sort T_H0 in seconds separately
for tracks 8 and 9, export one value per line without headers to
`$D/ali.txt` (82) and `$D/daren.txt` (53). Append
`--times "$D/ali.txt" "$D/daren.txt"` to the boundary command to
compare one-based case indices and errors. The file reader was checked
with exported figure times, giving 48 cases with identical keys and
scores. The reviewer reports 49 cases and 17.799 → 17.436 ms using
the table. That step remains unverified locally.

If the default version changes, use [v1](https://arxiv.org/pdf/2609.12593v1).
Expect scenes 3 and 8, 205 forecasts, MAE 19.490539 to 19.837006 ms.
Scenes 4 and 9, 143 forecasts, 23.640800 to 24.317877 ms. Each case
gives scene, B name, A, B and stale A stem indices (one-based within
each color, zero if absent), B clock seconds, clipped A change,
observed mean gap, seven predictions in header order and saving (ms).

Tick endpoints and colors are fixed from visual inspection. A second
implementation used integer color contrasts and neighborhood comparisons
at raster row 410, then rational clock differences and a backward
history scan. It matched the 676 stem count, all 348 cases, targets and
predictions within .00000051 ms and all four corrected sign subsets.
The first sign subsets and reason for the change are in the plan.

## Two tags on one whale

[Source check](../theories/failed/two-tags.md) · [Plan](two-tags-plan.md) ·
[S160W](../SOURCES.md#s160w-norway-2019-paired-tags) ·
[S164F](../SOURCES.md#s164f-double-deployments).
Run from the root with an empty external D, Python 3.14.8 and curl.
The only manual assignments come from the field tables.

```sh
f=Supplementary_data.Rdata
curl -fsSL --retry 2 "https://raw.githubusercontent.com/PaulWens/sperm-whale-RL-v-Distance/0a36e4c7cccc514bf19796b3ae5f087bda9d4904/$f" -o "$D/$f"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install rdata==1.1.0 numpy==2.5.5 pandas==3.1.2 xarray==2026.12.0
"$P" -I experiments/two_tags.py "$D/$f" --details
```

Check nearest / completed errors of 0 / 154 on 558 and 133 / 251
on 1,144. The R reader warns about time classes and returns numeric
epoch seconds. The script checks the file hash and exact minute steps.
Cases print A, B, B row, prior B row, nearest, completed and guarded
A rows, signed A minus B start in seconds, absolute depth difference
in metres, B baseline mask, then B, prior B, nearest, completed and
guarded buzz flags. Rows are one-based positions in mtab. An independent
nearest-time and backward join matched all 8,378 directional rows,
depths and flags. A separate interval check matched all contradiction
counts. Reverse views reuse the same observations.

## Duration at onset

[PR #151](https://github.com/DenisSergeevitch/whales2human/pull/151)
· [Plan](duration-before-entry-plan.md) · [Results](../theories/failed/duration-before-entry.md).
Set D to an external directory containing the 27 [May worksheets](#other-recordings)
in S04. Fetch [S19A](../SOURCES.md#s19a-retagged-deployment) as below.
The script checks [May](inputs.sha256) and [CSV](paired-opening.sha256)
hashes. From the repository root with Python 3.14.8 run

```sh
f=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$f" -o "$D/$f"
python3 -m venv "$D/duration-env"
P="$D/duration-env/bin/python"
"$P" -m pip install numpy==2.5.5 xlrd==2.0.2
"$P" -I experiments/duration_before_entry.py "$D" --details
"$P" -I experiments/duration_before_entry.py "$D" --details --transfer
```

Expect 402 of 839 diagnostic pairs with A still ending or continuing
at B's start. For the main forecast expect 554 and 164 starts,
History → Update .05012739 → .04849269 and .04890792 → .04753146.
Detail rows give day, file, P (0 in diagnostic), A, B, B role, B duration,
train mean and full A prediction, then Last, History and Update for
the main cases. Times in seconds, source rows count headers. No manual
matching. A separate decimal-time enumeration with augmented least squares
checked all 1,557 row selections and predictions including diagnostics.

## Overlap without roles

[T-129](../theories/current/role-free.md) · [Plan and checks](role-free-plan.md).
In external D use the [S01](../SOURCES.md#s01-dominica-dialogues) dialogues
and [S05](../SOURCES.md#s05-birth-encounter) Haifa CSV from
[Other recordings](#other-recordings) following [inputs.sha256](inputs.sha256).
Add only the 33 [S62R](../SOURCES.md#s62r-remote-codas) Remote XLS files
from [paired-opening.sha256](paired-opening.sha256). Python 3.14.8.

```sh
python3 -m venv "$D/roles-env"
P="$D/roles-env/bin/python"
"$P" -m pip install numpy==2.5.5 xlrd==2.0.2
"$P" -I experiments/role_free.py "$D" --details
```

Expect 663/374.72542 after the directional screen, 665/653.72198
without labels or screening. The first free track crosses 1.77 in
999/999 draws, keeping original roles where possible in 1/999.
Each pair line gives file, earlier and later rows (including CSV
headers, XLS without header), labels (zero for anonymous), elapsed
seconds and whether retained for the directional comparison. File
lines give group, day or name, file, mark count, span in seconds
and counts of possible copies and close starts. For anonymous data
the directional comparison is unused.

A separate directed-pair enumeration using exact fractions for
the expectations matched all 3,047 pairs across the tables. For a
hand check, two equal one-second marks in a five-second segment have
two chances of 1/5 each. A single observed overlap gives a ratio of
2.5 if assigned different tracks. A separate simulation using sorted
endpoints, occupied-track sets and the same random uniforms matched
the four distributions and threshold counts.

## Gulf ascent test

[Report](../theories/failed/gulf-ascent.md) · [Plan](gulf-ascent-plan.md) ·
[S160W](../SOURCES.md#s160w-norway-2019-paired-tags) ·
[S174G](../SOURCES.md#s174g-gulf-trio).
Run from the root with an empty external D, Python 3.14.8 and curl.

```sh
f=Supplementary_data.Rdata
curl -fsSL --retry 2 "https://raw.githubusercontent.com/PaulWens/sperm-whale-RL-v-Distance/0a36e4c7cccc514bf19796b3ae5f087bda9d4904/$f" -o "$D/$f"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install rdata==1.1.0 numpy==2.5.5 pandas==3.1.2 scipy==1.18.1 xarray==2026.12.0 pypdf==7.4.2 pillow==13.0.0
curl -fsSL --retry 2 'https://espis.boem.gov/final%20reports/3041.pdf' -o "$D/swss.pdf"
"$P" -I experiments/gulf_ascent.py "$D/$f" --gulf "$D/swss.pdf" --details
```

Omit --gulf and its path for Norway only. Expect time-class warnings
as rdata returns numeric epoch seconds. Check 946 Norwegian predictions
and 429 Gulf predictions, respective average savings .003446 and
−.002938. Each detail line gives recipient, original one-based table
row or local minute from midnight, donor flags, target and both
probabilities. The automated test reads Figure 5.7.6 directly and
needs no manual marks. For an independent reading use the 1200 by 900
Im12 on PDF page 128. Record visible hollow triangle center columns
(zero based) by eye, one space-separated line per panel from top to
bottom, and supply that external text file with --manual. Approximate
crowded centers separately where visible. The hand sensitivity depends
on this judgment. The paper's exposure interval is hard-coded.

## Bahamas echo test

[Evidence gap](../theories/current/bahamas-echo.md) · [Plan](bahamas-echo-plan.md) ·
[S185B](../SOURCES.md#s185b-bahamas-tracks).
Use an empty external D, Python 3.14.8 and curl from the repository root.

```sh
u=https://glotin.univ-tln.fr/PIMC/DEMO
curl -fsSL --retry 2 "$u/VIDEO/PIMCTRACK_V30_Bahamas_demo_NORMAL_hydro1.mp4" -o "$D/Bahamas-B2.mp4"
u=$u/demo_3d/data
curl -fsSL --retry 2 "$u/hydr1_19502p.wav" -o "$D/hyd1.wav"
curl -fsSL --retry 2 "$u/coordonnees_hydros.txt" -o "$D/hydgeom.txt"
for k in 1 2 3 4 5; do
  curl -fsSL --retry 2 "$u/position_baleine_$k.txt" -o "$D/autec$k.txt"
done
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 av==19.1.0 scipy==1.18.1
"$P" -I experiments/bahamas_echo.py "$D" --details --plant
```

Check 4,467 peaks, 231 earlier peaks with candidate inverted returns,
17 hits across all tracks using 15 distinct later peaks and no passing
track. Hit lines give track, earlier sample, delay in milliseconds,
inverted correlation and alternative count including the selected hit.
Only the optional --plant control should pass track 3. The detector
uses decoded samples, so use the pinned decoder and check counts
if moving to a different platform. No manual assignments.

## Guadeloupe echoes

[Path check](../theories/current/guadeloupe.md) · [Plan](guadeloupe-plan.md) ·
[S188G](../SOURCES.md#s188g-guadeloupe-echoes). From the repository root
with Python 3.14.8, curl and an empty external directory D. Allow about
0.82 GB downloaded and 1.16 GB of WAVs plus the environment. If the
server declines ranges, extract the 25 [listed](guadeloupe.sha256)
WAVs from ZIP 121020 into D and omit --download.

```sh
python3 -m venv "$D/env"
"$D/env/bin/python" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0
"$D/env/bin/python" -I experiments/guadeloupe.py "$D" --download --details
"$D/env/bin/python" -I experiments/guadeloupe.py "$D" --plant
```

Check 1,343 inverted matches, 1,159 kept, 74 regular histories,
zero qualifying pairs. The 27 recent lines give minute, last samples
and periods for A then B (two starts followed by two periods), shared
count and signed range separation in samples. No shared count is zero.
Train lines give four starts, four lags and median period in samples.
History lines give distinct starts, windows sharing a mark and largest
reuse count. Strongest lines give peak indices, aligned lag, filtered
cosine, raw and filtered correlations. With --plant only, expect
150/150 recovered and 19 scored cases in the first minute. No manual
assignments. No measurements from injected signals enter the field test.

## Sparring level

[T-195](../theories/failed/sparring-level.md) · [Plan](sparring-level-plan.md) ·
[S130](../SOURCES.md#s130-mauritius-sparring). Use an empty external D,
Python 3.14.8 and curl from the repository root.

```sh
curl -fsSL --retry 2 https://arxiv.org/pdf/2609.12593v1 -o "$D/berkenbaum.pdf"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 pypdf==7.4.2
"$P" -I experiments/sparring_level.py "$D/berkenbaum.pdf" --details
"$P" -I experiments/sparring_level.py "$D/berkenbaum.pdf" --bottom
```

Check scenes 3 and 8, 135 and 50 forecasts, mean absolute dB error
1.659183 → 1.838120 weighted equally by scene. With --bottom expect
1.892784 → 2.056275. No clear cutoffs. The two stress scenes give
150 cases. Case lines give scene, B name, one-based A and B ends,
B minus target, A adjustment, then residuals for last, six, reversed,
stale, own trend and both. Equal rows count scenes. Future columns
are B, earlier A and future A. The code checks the PDF hash and
track totals. No manual mark changes or figures written.

## Regional rhythm

[T-204 result](../theories/failed/regional-rhythm.md) · [Plan and audit decisions](regional-rhythm-plan.md) · [Code](regional_rhythm.py)

Use Python 3.14 (tested on 3.14.6). Prepare the external directory
`D` as in [Other recordings](#other-recordings). Use the original
bytes. The script checks [launch hashes](inputs.sha256), the
[S19A](../SOURCES.md#s19a-retagged-deployment) hash and
[audio hashes](early-audio.sha256) before reading the files.

* Development needs both [S01](../SOURCES.md#s01-dominica-dialogues)
  CSVs in `S01`, [S02](../SOURCES.md#s02-pacific-codas) v2 in `S02`,
  the seven [S06](../SOURCES.md#s06-depth-and-posture) v2
  `prh10.mat` files for 106a, 114b, 119b, 061b, 078a, 085a and 090b
  in `S06`, and the S19A CSV at the root of `D` as in [Early entry](#early-entry).
* Transfer adds the 27 launch [S04](../SOURCES.md#s04-may-recordings)
  worksheets in `S04`. For the optional waveform check, add ten mono
  FLACs there. Use stems `sw140a_Coda_2` and 3, `sw140b_Coda_11`,
  12, 13 and 25, and `sw143a_Coda_3`, 4, 5 and 7.

```sh
D="$HOME/whales2human-inputs"
python3 -m venv "$D/region-env"
P="$D/region-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 xlrd==2.0.2 soundfile==0.14.0
"$P" -I experiments/regional_rhythm.py "$D" --details
"$P" -I experiments/regional_rhythm.py "$D" --transfer --details
"$P" -I experiments/regional_rhythm.py "$D" --audio --details
```

Expect 1,756/3,390 versus 73/7,005 for five clicks. Primary Brier
errors are .048514 → .053401 on 86 and .232644 → .229692 on 32.
`--details` prints every triple, counting the header as row one.
Read prior B, A, next B in time order. The three binary fields show
their opening patterns. Lead is seconds from A's fifth click.
`isolated` gives the call separated by the pulse check, if any.
Positive savings favor doubling. `--audio` includes transfer and
prints 30 waveform checks. Only one passes, on 140b sheet 25.
No hand labeling or fitted model files needed.

## Regular click time

[Report](../theories/failed/regular-time.md) · [Plan](regular-time-plan.md) ·
[S148M](../SOURCES.md#s148m-norwegian-minute-records).
From the root with an external D and Python 3.14.8.

```sh
python3 -m venv "$D/regular-env"
P="$D/regular-env/bin/python"
"$P" -m pip install rdata==1.1.0 pandas==3.1.2 numpy==2.5.5 xarray==2026.12.0
F="$D/Manuscript_mtab_etab.Rd"
curl -fsSL --retry 2 https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434262/Manuscript_mtab_etab.Rd -o "$F"
"$P" -I experiments/regular_time.py "$F" --transfer --details
"$P" -I experiments/regular_time.py "$F" --transfer --details --own
```

Omit `--transfer` for the fit group only. The reader warns about R
POSIX classes and supplies numeric seconds. The code checks the file
digest, 60 s spacing, recording origins and duration bounds. Expect
761 training rows, then 141 and 181. Primary MSE 119.979 → 119.432
and 166.754 → 165.983. With `--own`, 117.274 → 116.540 and 165.387 →
165.330. MSE columns give last, B only, baseline, updated, reverse
and mean update. The baseline uses both whales unless `--own`.

The two letters after the deployment day give donor then recipient.
Row lines give A and B archive row names, A observed and expected,
last and observed B, B-only prediction, baseline, updated prediction
and squared error saved. An independent forward search from each A
minute and augmented least squares with reordered features agreed on
all 1,083 keys and both sets of predictions and savings within .00000051.
A fresh environment reproduced the printed results. No manual joins.

## First voice

[Plan and decisions](first-voice-plan.md) · [Results and controls](../theories/failed/first-voice.md)
· [S01](../SOURCES.md#s01-dominica-dialogues), [S19A](../SOURCES.md#s19a-retagged-deployment).
From the repository root with Python 3.14.8 and D set to an empty
external directory. Leave both source files and logs there.

```sh
mkdir -p "$D"
curl -fsSL --retry 2 https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv -o "$D/DominicaCodas.csv"
file=dswp-2014-2016-retagged-maor-2025.csv
curl -fsSL --retry 2 "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$file" -o "$D/$file"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
"$P" -I experiments/first_voice.py "$D" > "$D/dev.log"
"$P" -I experiments/first_voice.py "$D" --later > "$D/later.log"
"$P" -I experiments/first_voice_check.py "$D" "$D/dev.log" "$D/later.log"
"$P" -I experiments/first_voice.py "$D" --audit-clocks
curl -fLsS --retry 2 https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/sperm-whale-dialogues.csv"
"$P" -I experiments/first_voice_gaps.py "$D"
"$P" -I experiments/first_voice.py "$D" --recover > "$D/positive.log"
"$P" -I experiments/first_voice.py "$D" --recover --later > "$D/positive-later.log"
"$P" -I experiments/first_voice_check.py "$D" "$D/positive.log" "$D/positive-later.log" --recover
grep -v '^trial ' "$D/dev.log" "$D/later.log"
```

Expect 184 known and five unknown development cases in the original
audit. Main decisions give 45 development and 13 later. Trial rows
give date, CSV lines for A, W and C, different flag, target line
(zero for no marked start with later follow-up) and timing forecast.
The three errors compare timing, adjusted and opposite. The second
reader gives hits and totals for similar then different, date-adjusted
difference and six errors for timing, adjustment, always subtract,
always add, .5 and .5 with adjustment. It verifies all 58 first
choices and checks that line 396 excludes its whole recording.
The optional positive-gap sensitivity also needs S01 dialogues.
Expect 3,930 count-complete rows and a second check of 83 and 16
predictions. All source line numbers count the header as one.

## Calf stay

[Plan](calf-stay-plan.md) · [Results](../theories/current/calf-stay.md)
· [Hashes](calf-stay.sha256). From the repository root with Python
3.14.8 and D set to an empty external directory. Allow 1 GB plus
the environment. The first script checks all 17 files. No manual marks.

```sh
mkdir -p "$D"
raw=https://raw.githubusercontent.com
curl -fsSL --retry 2 "$raw/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv" -o "$D/sperm-whale-dialogues.csv"
file=dswp-2014-2016-retagged-maor-2025.csv
curl -fsSL --retry 2 "$raw/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$file" -o "$D/$file"
tags=https://elsevier.digitalcommonsdata.com/public-files/datasets/msvscjgtfp/files
curl -fsSL --retry 2 "$tags/2c31b89a-60b6-49cf-8d41-097e9b534d3e/file_downloaded" -o "$D/sw14_106aprh10.mat"
curl -fsSL --retry 2 "$tags/ce2011a4-318c-44a0-bd69-f294450fe6d8/file_downloaded" -o "$D/sw14_106bprh10.mat"
curl -fsSL --retry 2 "$tags/db0de7b4-56c8-41eb-826a-b4d0aa7cbc72/file_downloaded" -o "$D/sw14_119aprh10.mat"
curl -fsSL --retry 2 "$tags/aee25f53-1201-420d-abaf-8125b012f5c8/file_downloaded" -o "$D/sw14_119bprh10.mat"
curl -fsSL --retry 2 "$tags/db5224fd-a9de-4309-a43d-734e19d1a3d3/file_downloaded" -o "$D/sw15_078aprh10.mat"
curl -fsSL --retry 2 "$tags/945a363a-72c7-4a28-ae5b-ab2817e8841a/file_downloaded" -o "$D/sw15_078bprh10.mat"
curl -fsSL --retry 2 "$tags/ada762ea-9210-4f48-af5c-1316204ad967/file_downloaded" -o "$D/sw15_078cprh10.mat"
curl -fsSL --retry 2 "$tags/b3458fd3-b4bd-416a-ac1f-814f1c34def1/file_downloaded" -o "$D/sw15_090aprh10.mat"
curl -fsSL --retry 2 "$tags/47108743-c5e1-4ebc-a4c4-f35ef2bf8df0/file_downloaded" -o "$D/sw15_090bprh10.mat"
curl -fsSL --retry 2 "$tags/f002e98a-51bc-4a7e-adf4-414984bdb90b/file_downloaded" -o "$D/sw15_091aprh10.mat"
curl -fsSL --retry 2 "$tags/d93e9108-2c46-4301-b5cc-4563c22951cf/file_downloaded" -o "$D/sw15_091bprh10.mat"
curl -fsSL --retry 2 "$tags/141fb6c6-4764-43b6-bcc4-3dc6b68ce10c/file_downloaded" -o "$D/sw15_100aprh10.mat"
curl -fsSL --retry 2 "$tags/a877ae86-bd37-4646-88f6-29ead14f2e7e/file_downloaded" -o "$D/sw15_100bprh10.mat"
curl -fsSL --retry 2 "$tags/d0af1f15-e019-4f98-baca-01ae7c4bf321/file_downloaded" -o "$D/sw16_133aprh10.mat"
curl -fsSL --retry 2 "$tags/b844b5a5-d3e9-494b-a6b0-780dfed8e99d/file_downloaded" -o "$D/sw16_133bprh13.mat"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
"$P" -I experiments/calf_stay.py "$D" > "$D/stay.log"
"$P" -I experiments/calf_posture.py "$D" "$D/stay.log"
cat "$D/stay.log"
```

Expect 12 cases, 12 correct from tempo, 10 from recipient speed alone,
12 from either speed. No 2016 recipient survives the exclusions.
The case lines give S01 row, A, B, fast, both speeds in m/s, B pitch
in degrees, visit delay in seconds, mapped B onset and fifth click
in ns and matching B rows with signed fifth-click residuals in ns.
The check reports sound, speed and speed with pitch, then depth,
time since shallow and peak depth alone and each with speed.
Expect 12, 10, 10, 10, 8, 10, 12, 11, 12. Path shortfalls in ms are
at 1,536 then 1,600 m/s, each for the observed gap then 20 m less.

## Bottom pressure test

[Plan](bottom-pressure-plan.md) · [analysis](bottom_pressure.py) · [results](../theories/current/bottom-pressure.md).
Use [S09](../SOURCES.md#s09-whalesonic). Set `D` to an empty directory
outside the checkout. The ten original FLACs use about 3.1 GiB.
Skip the downloads if the files and `channels.yaml` are already
there. The optional [buoy check](bottom_buoys.py) uses public byte
ranges via curl. Omit `--remote` to read the original HDF5 in `D`.
Python 3.14.8, libsndfile 1.2.2. All sample hashes are checked.

```sh
python3 -m venv "$D/bottom-env"
P="$D/bottom-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 h5py==3.16.0
url=https://libdrive.ethz.ch/public.php/dav/files/teraP2NGnZWWSAi/BottomHydrophones
while read -r hash file; do
  curl -fLsS --retry 2 "$url/flac/$file" -o "$D/$file" || exit 1
done < experiments/bottom-pressure.sha256
curl -fLsS "$url/channels.yaml" -o "$D/channels.yaml"
"$P" -I experiments/bottom_pressure.py "$D" --transfer --details --audit
"$P" -I experiments/bottom_pressure.py "$D" --next --details --audit
"$P" -I experiments/bottom_pressure.py "$D" --extra --details --audit
"$P" -I experiments/bottom_buoys.py "$D" --remote --bounds
```

The first command includes development. Expect 27/32 transfer
forecasts verified, 20/26 on the next file and 43/55 on extra
dates. The December 19 gain flips from +.001111 to −.006296
under the alternative pulse check. Zero of four buoys corroborate
the candidate. No manual pulse decisions needed for replay.

Trial lines give day (`next` means December 19 at 22:10), A and B
path IDs, three A and three B arrival times, B period, number of
sensors showing a rise on A, B and earlier A, baseline probability,
status and observed gap (zero for missing). Times and gaps use
50 kHz ticks from file start. The audit prints B reference time,
candidate triplet, shifted sensor offset in ms in the shift field,
timing errors and waveform correlations. On a `supported` line the
shift follows the B reference tick and error is in ticks. Rejected
peaks name the sensor, tick, RMS/background ratio and competing
peak offset. Buoy lookup uses Tetra-A at 100 kHz on each recorder
from 852 to 874 seconds, hashing little-endian float32 bytes.

## Spectra across receivers

[T-202](../theories/failed/sensor-shape.md) · [Plan](sensor-shape-plan.md)
· [Scorer](sensor_shape.py). Use the original files outside the
checkout. Tested with Python 3.14.7 and libsndfile 1.2.2.

For [S04](../SOURCES.md#s04-may-recordings), take both the first-sheet
workbooks and the corresponding mono FLACs in the linked public
folders. Download `sw140a_Coda_{2,3,15,16}` and
`sw140b_Coda_{19,21,26}`, one .xls and .flac per stem, to the same
directory D. [Exact names and SHA-256](sensor-shape.sha256).
Include the three b files omitted in the launch replay. The code
matches rows automatically. Leave the worksheets in original order.

```sh
D="$HOME/whales2human-inputs/T202"
mkdir -p "$D"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.3 scipy==1.18.1 soundfile==0.14.0 xlrd==2.0.2
# Put the 14 S04 files in D before running this line.
"$P" -I experiments/sensor_shape.py "$D" --details
```

For [S09](../SOURCES.md#s09-whalesonic), only two files from the
[bottom manifest](bottom-pressure.sha256) are required (about
614 MB). The two arms can run separately. Both verify hashes.

```sh
url=https://libdrive.ethz.ch/public.php/dav/files/teraP2NGnZWWSAi/BottomHydrophones/flac
for day in 19 21; do
  file="2023-12-$day--22-00-00.flac"
  curl -fLsS --retry 2 "$url/$file" -o "$D/$file" || exit 1
done
"$P" -I experiments/sensor_shape.py "$D" --north --details
```

Expect 9 + 13 timing links. R compares the same click across sensors,
C different clicks on one sensor, X exchanged links across sensors.
The first `both primary` line gives 0/4 wins against each, median
R/C 1.059975. Ignoring roles gives 2 and 1 wins in 10 comparisons.
Norway gives 14/18 and 28/29 against C, 16/18 and 29/29 against X,
equal-date R/C .756576. Strict and short are separate sensitivities.

`link` prints files, one-based worksheet rows including the header,
focal flags, length, worst gap discrepancy and onset residual in
60 kHz ticks. `case` gives the two linked row pairs or path IDs
and two triples of 50 kHz ticks from file start, rule and usable
index count, then distances and ratios. `index` shows minimum peak
to background ratio, clipping flag and shifted ratio.

## Level and delay on two tags

[Question and result](../theories/failed/level-delay.md) · [plan](level-delay-plan.md)
· [S04 credits and originals](../SOURCES.md#s04-may-recordings).
Use the same [14 files](sensor-shape.sha256) as the [May spectrum
test](#spectra-across-receivers) immediately above. Put the seven
workbooks and their seven corresponding 60 kHz mono FLACs directly
in `$D/S04`. The b clips 19, 21 and 26 are overlapping views for
this measurement. Both programs verify these inputs. The first
imports [#202](sensor_shape.py) for reading, matching, pairing
and sampling windows, leaving its code and pins unchanged.

Tested with Python 3.12.14 and FFmpeg 7.1.5 on PATH for the second
decoder. From the repository root, with external input directory D

```sh
python3.12 -m venv "$D/level-env"
P="$D/level-env/bin/python"
"$P" -m pip install numpy==2.3.5 scipy==1.17.0 soundfile==0.14.0 xlrd==2.0.2
export OPENBLAS_NUM_THREADS=1
"$P" -I experiments/level_delay.py "$D/S04" --details > "$D/level.txt"
grep -E '^(pair primary|total blind|bound|ppm|five pairs|rotation)' "$D/level.txt"
"$P" -I experiments/level_delay_audit.py "$D/S04" "$D/level.txt"
```

The scorer first checks positive, negative and ambiguous synthetic
examples under two gain and clock settings. For each `pair` read mode,
selection, file stems, X rows a/b, Y rows a/b, positions used, positions
with clipping, ΔL in dB, ΔD and time limit in ms, then the decision.
A missing score means fewer than two usable positions. A vote
requires both margins. Expect 7/10 blind sign agreements but no votes.
The opposite-credit comparisons reuse four of these ten pairs.
The `no_clip` screen removes clipped positions alone. Expect seven
supported pairs from two windows and one vote from one window,
versus ten pairs from two windows and no votes in the primary test.
Both recording windows belong to the same date.

Each `bound` line gives the number of candidate pairs, signal-supported
pairs, level and timing passes separately, joint passes, maximum disjoint
joint passes and minimum and maximum correct among sets of that size.
Expect zero primary joint passes in 36 and 78 choices and one
clipping-only pass at a15/b19 rows 13/10 and 18/14. Both programs give
54.00002 ppm to five decimals for the retrospective five-pair limit.
The audit reconstructs the worksheet links from the original rows
and checks the primary and clipping-only contrasts, including the
repeated comparisons in the two panels. No manual pair selection.

## Clip boundary check

[T-133](../theories/failed/window-timing.md) asks whether an isolated excerpt's length can give away a marked ending. Use the [S01 file](#start-with-one-file) and [S07 audio](../SOURCES.md#s07-wham-clips). This is a historical archive test. [First plan](window-check-plan.md) · [Length-blind lookup](window-identity-plan.md) · [Later challenges](window-guard-plan.md).

Use a fresh external directory `D` as at the top of this page. The following download gets the 1,501 original WAVs (585 MB) from the pinned public release. Skip the loop if you have those files already. Keep filenames and bytes unchanged.

```sh
mkdir -p "$D/S07"
(
  set -e
  u=https://huggingface.co/datasets/orrp/DSWP/resolve/a2e5d6dd02fc60343e1288c33314e14e8b7aa5be
  i=1
  while [ "$i" -le 1501 ]; do
    curl -fLsS --retry 3 "$u/$i.wav" -o "$D/S07/$i.wav"
    i=$((i+1))
  done
)
uv venv --no-project --python 3.12 "$D/window-env"
P="$D/window-env/bin/python"
uv pip install --python "$P" numpy==2.4.6 scipy==1.15.3
"$P" -I experiments/window_check.py "$D" --cases > "$D/window.txt"
"$P" -I experiments/window_identity.py "$D"
```

Tested with Python 3.12.3 and uv 0.13.9. A Python environment with the same NumPy and SciPy versions also works. Each script verifies S01 and the combined WAV checksum. No network calls or manual labels in the scoring code.

1. In `window.txt`, expect 599 shared pairs and 118/880 primary end hits against 363/31,680 displaced positions. The score is the difference in percentage points. Each shifted position competes against all 36 others, including the original prediction. The W03 search gives 12 decoy matches across three overlap groups and no true pattern. `--cases` adds two CSV sections. The first gives identical runs in zero-based PCM frames. The second gives every channel's component and winning offset in milliseconds, 0 for a central hit, `none` for no qualifying peak and `abstain` for incomplete coverage.
2. The second command rebuilds the 120 kHz components and matches one-second excerpts. It prints both channel counts, links missing exactly one mark, and every concordant row including misses. Expect 398 reference patterns, 13 links and **10/12** duration hits vs **0/132** displaced. The alternative gap reading gives 9/10. The sensitivity table gives signed error in samples, competing headers and flags for unseen endpoints and reverse matches.

The first run stopped at CSV export because of a missing import. Fixing the import left all scores and 599 overlap rows unchanged. Separate implementations checked all 2,634 channel rows, the duplicate grouping and the timing links. The independent grid check initially verified only three pairs because of an implementation error. After correction, it agreed with the peak search on all 599. A separate search using direct window sums and offset intersections reproduced all W03 detections.

## Count order

[T-284](../theories/failed/count-order.md) tests whether the older of two
past count classes improves a within-role forecast. Set `D` and obtain
[S01](#start-with-one-file) as above. Add the [S19A](../SOURCES.md#s19a-retagged-deployment)
file. Use Python 3.12 with NumPy 2.3.5 and new output paths outside the checkout.

```sh
mkdir -p "$D/S19A"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S19A/retagged.csv"
python3 -IB experiments/test_count_order.py
python3 -IB experiments/count_order.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/retagged.csv" --out "$D/count-run"
python3 -IB experiments/count_order_audit.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/retagged.csv" --out "$D/count-checks.json"
python3 -IB experiments/count_order_repeats.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/retagged.csv"
```

For the original analysis, expect six passing tests. The [planned](count-order-plan.md) verdict is
`failed`. On 582 S01 targets the equal-date gain was −0.022709 bits.
The pair-preserving upper tail was 0.9064. The [copying check](count-order-checks.md)
and [neighbor count](count-order-repeats.md) are post-result diagnostics.
They give 636 repeats in 720 pairs against 598.72 expected under a local
composition shuffle. Keep all row-level files private.

**Post-review [release check](../theories/failed/count-order.md#suspected-tag-release).**
Exclude codas ending at or after the suspected release time, then repeat
with a 30 s margin. Rebuild the sample and refit under each rule.
Both screens leave 568 triples. The gain is −0.016363 bits per target and the pair-preserving upper tail is 0.3169.

```sh
python3 -IB experiments/test_count_order_release.py
python3 -IB experiments/count_order_release.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/retagged.csv" > "$D/release284.json"
```

## Missing coda

[T-114](../theories/failed/masked.md) · @weals-theater with OpenAI Codex · [#114](https://github.com/DenisSergeevitch/whales2human/pull/114) · [Plan](masked-plan.md)

In the external directory `D`, place the [S01 dialogue CSV](#start-with-one-file),
[all 27 S04 worksheets and the S05 Haifa CSV](#other-recordings) and the
[S19A retagged CSV](../SOURCES.md#s19a-retagged-deployment) as `Assayag/roles.csv`.
Keep the original bytes. The [script](masked.py) checks the
[launch hashes](inputs.sha256) and the retagged file's hash.

Run from the repository root in a Python 3.12 virtual environment.

```sh
python3 -m pip install numpy==2.3.5 xlrd==2.0.1
python3 -I experiments/masked.py "$D" --transfer --details > "$D/masked.txt"
python3 -I experiments/masked_check.py "$D" "$D/independent.jsonl" --transfer --check "$D/masked.txt"
python3 -I experiments/masked_audit.py "$D"
```

Expect 326 development and 63 transfer windows. The 2023 birth recording
adds 1,419 masks from one encounter. The [independent replay](masked_check.py)
checks 1,808 trains to within 1e-8. [Additional checks](masked_audit.py)
enumerate rotation combinations and report count and rapid-train controls.
Compare the date-averaged
edit loss with and without the other voice's rhythms. A positive difference
(base minus augmented) favors adding those rhythms. The detailed output
keeps individual reconstructions and source rows outside the checkout.
Each JSON line begins with `{`. Times are elapsed seconds after the first
click, which is omitted. The four flank IDs give previous B, next B,
previous A and next A in that order. See [the extra comparison](masked-checks.md).

## Three earlier codas

[T-152](../theories/failed/dialogue-history.md) · [Plan](dialogue-history-plan.md) ·
[Post hoc check](dialogue-history-check.md). Keep `D` outside the checkout.
Use the S01 dialogue CSV from [Start with one file](#start-with-one-file).
For transfer, manually download all 27 original S04 spreadsheets and the
S05 CSV as in [Other recordings](#other-recordings), plus the S19A CSV
below. No manual labeling. The [script](dialogue_history.py) verifies
[launch hashes](inputs.sha256) and the [S19A hash](../SOURCES.md#s19a-retagged-deployment)
before use. Tested with Python 3.14.7 from the repo root.

```sh
python3 -m venv "$D/dialogue-env"
py="$D/dialogue-env/bin/python"
"$py" -I -m pip install numpy==2.5.3 xlrd==2.0.2
"$py" -I experiments/dialogue_history.py "$D"
f=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$f -o "$D/$f"
"$py" -I experiments/dialogue_history.py "$D" --transfer --details > "$D/dialogue.txt"
"$py" -I experiments/dialogue_history.py "$D" --transfer --project
```

Expect 184 development, 45 transfer and 600 birth cases. Latest minus
ordered squared error averages −.176595, −.730342 and −.210614.
With `--project` expect −.063856, −.144594 and −.181538. All development
and transfer dates are scored once per case within a run. Replays use
the same data.

`flow` lists first exclusions per date (missing entries are zero).
`check` gives contributing records, cases with distinct older vectors
and counts of invalid predictions in model order. Each `case` gives
date, recording, three A rows oldest first, prior B row, target B row
(one-based with header), four observed additional counts, 24 predictions
and six squared errors in repeat, own, latest, mean, ordered, swapped
order, possible echo flag and lag in seconds. A miss relative to latest
has fifth error greater than third. The echo and 500 ms checks filter
test cases only. Leave-one-record ranges keep all dates represented.

## Later repertoire

[Plan](later-repertoire-plan.md) · [analysis](later_repertoire.py) · [results](../theories/failed/later-repertoire.md).
Set D to an empty directory outside this checkout. Python 3.14.8
and curl. The script checks the hashes of [S01](../SOURCES.md#s01-dominica-dialogues)
and [S82R](../SOURCES.md#s82r-recording-identifiers).

```sh
mkdir -p "$D/S01"
python3 -m venv "$D/env"
"$D/env/bin/python" -m pip install openpyxl==3.1.5
curl -fsSL --retry 2 https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv -o "$D/S01/DominicaCodas.csv"
curl -fsSL --retry 2 https://raw.githubusercontent.com/Project-CETI/Database-for-ship-noise/3c0fe9dc49c08c315995ae92e4de9045e07f2b82/Results.xlsx -o "$D/Results.xlsx"
"$D/env/bin/python" -I experiments/later_repertoire.py "$D" --details
```

Expect 80 issued, 18 without later observations. Savings .00417042
on 21 early targets and −.00390470 on 41 later ones. Rotation tails
.006 and .924. Details give unit, recipient, both dates, counts,
target fraction, five forecasts, saving, companion counts and number
of unknown calls in shared recordings. No manual matching.

## Close lead

[Plan](close-lead-plan.md) · [analysis](close_lead.py) · [result](../theories/current/close-lead.md).
Use [S09](../SOURCES.md#s09-whalesonic) and [S87M](../SOURCES.md#s87m-norway-annotations).
Set D to an empty external directory. Allow about 4 GB of space.
Tested with Python 3.14.8, curl and libsndfile 1.2.2. The
[reader](lead_download.py) fetches public ranges. Add `--local`
to its two calls to use full original HDF5 files already in D.

```sh
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 h5py==3.16.0
url=https://zenodo.org/api/records/24194869/files
for f in 2023-12-19--22-10-13--fully_annotated_clip.wav annotated_no_orca_clicks.csv annotated_with_orca_clicks.csv; do
  curl -fsSL --retry 2 "$url/$f/content" -o "$D/$f" || exit 1
done
"$P" -I experiments/lead_download.py "$D"
"$P" -I experiments/close_lead.py "$D" --details
"$P" -I experiments/lead_download.py "$D" --transfer
"$P" -I experiments/close_lead.py "$D" --transfer --details
"$P" -I experiments/lead_local.py "$D"
```

[Checksums](close-lead.sha256) for WAV and CSV use file bytes.
For NPY use the decoded little-endian float32 sample bytes,
no header. IDs 0–9 follow FILES in the reader, then the buoy letter.
IDs 2 and 4 lack a primary channel and are skipped. Local checks
use A, B, C, Top in that order on each of three buoys.

Expect zero residual ticks on the 28 alignment checks. Trial lines
give path A and B reference ticks, signed leads on buoys B, C, D,
median and observed interval (zero for missing), all in 10 µs
ticks relative to excerpt start. Error order follows the results
table. Expect 12 manual-supported forecasts, 15 automated, one
later, zero primary transfer and three additional. The nine
extra channels in the [local check](lead_local.py) give no buoy
passing all criteria. No manual matching.

## Repeated buzzes and vertical reversals

[T-179 report](../theories/failed/repeated-buzz.md) · [plan](repeated-buzz-plan.md)
· [analysis](repeated_buzz.py) · [second calculation](repeated_buzz_check.py).

Use an empty directory outside the clone. Run from the root. Tested on
Python 3.14.6. Both scripts verify the original [S148M](../SOURCES.md#s148m-norwegian-minute-records)
and [S160W](../SOURCES.md#s160w-norway-2019-paired-tags) bytes. The
[2017 time limits](../SOURCES.md#s101t-paired-tag-times) are in the code.
No manual event choices or R execution.

```sh
D="$HOME/whales-t179"
mkdir -p "$D"
curl -fsSL --retry 2 https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434262/Manuscript_mtab_etab.Rd -o "$D/Manuscript_mtab_etab.Rd"
curl -fsSL --retry 2 https://raw.githubusercontent.com/PaulWens/sperm-whale-RL-v-Distance/0a36e4c7cccc514bf19796b3ae5f087bda9d4904/Supplementary_data.Rdata -o "$D/Supplementary_data.Rdata"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 pandas==3.1.2 rdata==1.1.0 pyreadr==0.5.9 scipy==1.18.1
"$P" -I experiments/repeated_buzz.py "$D" --details > "$D/train.txt"
"$P" -I experiments/repeated_buzz_check.py "$D" "$D/train.txt"
"$P" -I experiments/repeated_buzz.py "$D" --transfer --details > "$D/test.txt"
"$P" -I experiments/repeated_buzz_check.py "$D" "$D/test.txt" --transfer
```

Expect 17/178 training and 129/832 test reversals. Test log loss
.372745 → .374465, rotation tail .4835. The rdata warnings about
POSIXct and POSIXt reflect use of numeric Unix seconds. The checker
reads timestamps with pyreadr, starts at A, fits by BFGS and checks
the cases, probabilities and losses. Its post hoc check removes
41869–70 from the similar-depth cases, changing +.001373 to −.002843.

In each output, the final CSV lists every forecast. `row` is B's R
row name at forecast time, `anchor` and `repeat_row` are A's two R
row names. Hour is the integer Unix hour, lag in seconds since A's
second minute ended. Prior, last and change are consecutive B depth
changes in metres, positive down. Gap is A end depth minus B forecast
depth. The flags are repeat, observed reversal y and earlier reversal
pre (blank if ineligible). q estimates repeat probability, c is C's
log odds, r is repeat minus q. H, C, F and opposite are probabilities,
gain is C loss minus F loss. Matched row is the other B case in
the local comparison. The summary's bound gives the slope of loss at
zero, best nonnegative coefficient and resulting saving.

## Shared foraging

[Plan](shared-foraging-plan.md) · [analysis](shared_foraging.py) · [results](../theories/failed/shared-foraging.md).
Use [S23](../SOURCES.md#s23-norway-sonar-states) and [S95T](../SOURCES.md#s95t-norway-deployment-clocks).
Use an empty external directory D, Python 3.14.8 and curl.
Table 1 clock values are in the script. The second run shifts all three
clocks two hours earlier as in #148. Scores must agree. No manual matching.

```sh
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
file=spermwhale_sonar_state_series.csv
curl -fsSL --retry 2 "https://zenodo.org/api/records/5014421/files/$file/content" -o "$D/$file"
"$P" -I experiments/shared_foraging.py "$D/$file" --details
"$P" -I experiments/shared_foraging.py "$D/$file" --details --recording
```

Expect 7,182 training rows and 654, 652 and 658 target minutes.
Brier .06676689 to .06695817, shift tail .864. The ten-minute
alternative saves .00017082 and the joint upper tail is .194.
Each minute line prints tag, target and two donor window starts
in seconds since midnight July 18 on the selected clock, cue, outcome and the six
probabilities in the order of the forecast table. Donors are
alphabetical excluding the recipient. All source hashes checked
by the script for the input CSV.

For [PR #157](https://github.com/DenisSergeevitch/whales2human/pull/157),
compare the same tags against [S148M](../SOURCES.md#s148m-norwegian-minute-records)
using D, P and file above.

```sh
curl -fsSL --retry 2 https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434262/Manuscript_mtab_etab.Rd -o "$D/Manuscript_mtab_etab.Rd"
"$P" -m pip install rdata==1.1.0 pandas==3.1.2 xarray==2026.12.0
"$P" -I experiments/foraging_depth_clock.py "$D/$file" "$D/Manuscript_mtab_etab.Rd"
```

Expect 1,054, 679 and 652 common rows. Median absolute differences
in first depth are .138, .155 and .183 m on elapsed time. The R reader
warns about the timestamp class and returns numeric epoch seconds.
The script checks them against each origin. A separate nearest-time
search through all rows recovered all counts, medians and worst rows.

## Feeding buzzes after a gap

[T-368 report](../theories/failed/buzz-direction.md) · [plan](buzz-direction/plan.md)
· [decisions and correction](buzz-direction/decisions.md) · [scorer](buzz-direction/score.py)
· [separate check](buzz-direction/check.py) · [sources](../SOURCES.md#s368p-buzz-direction-comparison).

From the repository root in a POSIX shell, with curl and Python 3.13
(tested with 3.13.13). Use an external directory for inputs and output.
Download links, versions and terms are in [S148M](../SOURCES.md#s148m-norwegian-minute-records)
and [S160W](../SOURCES.md#s160w-norway-2019-paired-tags). The scorer
checks SHA-256 before decoding either table. No R code or manual matching.

```sh
D=$(mktemp -d)
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install rdata==1.1.0 numpy==2.5.5 pandas==3.1.2 xarray==2026.12.0
curl -fsSL --retry 2 https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434262/Manuscript_mtab_etab.Rd -o "$D/Manuscript_mtab_etab.Rd"
curl -fsSL --retry 2 https://raw.githubusercontent.com/PaulWens/sperm-whale-RL-v-Distance/0a36e4c7cccc514bf19796b3ae5f087bda9d4904/Supplementary_data.Rdata -o "$D/Supplementary_data.Rdata"
"$P" -I experiments/buzz-direction/score.py "$D" --details > "$D/run.txt"
"$P" -I experiments/buzz-direction/check.py "$D" "$D/run.txt"
grep -E '^(audit pooled|screen|result|equal groups|shifts|RETIRE)' "$D/run.txt"
```

With `--synthetic` the scorer needs only the environment. With `--dev`
it reads only S148M. The full run prints all 905 forecasts as `row`
lines in the external file. The header gives A and B deployment IDs
and original R row names, gap in seconds after A's minute, cue, target
and later control (nan if missing), three probabilities for B, the
context estimate *q* for A and log loss saved. Read in header order
`own context q updated saved`. A negative saving means the update
hurt. The checker uses the same decoder, scans from A in seconds
instead of from B in tenths of a second and independently solves
the regressions by weighted least squares. Expect `Verified 905 rows`
to within 1e-9 and 11,050 exact transposes out of 11,795 forward
pairs in the separate [#339](https://github.com/DenisSergeevitch/whales2human/pull/339)
audit.

Compare the [exclusions and earlier scores](buzz-direction/README.md).
The 2019 log loss goes from .412978 to .402993 on 411 decisions
with 51 starts. Expect 21/999 shifts matching or beating the observed
saving, a gain on one of four pairs and the final line `RETIRE`.

## Return clock

[Plan](return-clock-plan.md) · [analysis](return_clock.py) · [result](../theories/current/return-clock.md).
Use the S01 dialogues and all 27 S04 worksheets [above](#other-recordings).
Keep `D` outside the checkout. Add the [S19A](../SOURCES.md#s19a-retagged-deployment)
table. All inputs are checksum checked. Tested on Python 3.14.8.

```sh
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/dswp-2014-2016-retagged-maor-2025.csv"
python3 -m venv "$D/clock-env"
"$D/clock-env/bin/python" -m pip install numpy==2.5.5 scipy==1.18.1 xlrd==2.0.2
"$D/clock-env/bin/python" -I experiments/return_clock.py "$D" --details
```

After the [two-tag correction](../theories/current/return-clock.md#two-tag-correction),
expect 493 development returns (+.0000501 bits) and 133 transfer returns
(+.0272439, shift tail .012). Details show conflicting links and abstained
windows before the retained trials. Add `--original` for the first estimates.
The original run has 523 development returns (+.0058412 bits), 133 transfer returns
(+.0288154 bits), shift tail .010. Last digits can vary with math libraries.
Each `trial` line gives date, recording, 1-based anchor and return rows
(including the header), seconds, flag for A within 100 ms before return,
baseline bits, updated bits and savings. Post hoc checks follow. Use
`--development-only` to skip transfer and diagnostics.

## Pursuit rate

[PR #101](https://github.com/DenisSergeevitch/whales2human/pull/101)
uses [S101B](../SOURCES.md#s101b-buzz-tables) with clock origins in
[S95T](../SOURCES.md#s95t-norway-deployment-clocks) and
[S101T](../SOURCES.md#s101t-paired-tag-times). Set D to an empty directory
outside the checkout. Run from the repository root with Python 3.14.8.

```sh
curl -fLsS 'https://public-pages-files-2025.frontiersin.org/articles/417124/file/Data_Sheet_1.ZIP/417124_supplementary-materials_datasheets_1_zip/1' -o "$D/feed1.zip"
python3 -m venv "$D/env"
"$D/env/bin/python" -m pip install numpy==2.5.5
"$D/env/bin/python" -I experiments/pursuit_rate.py "$D/feed1.zip" --details
"$D/env/bin/python" -I experiments/pursuit_rate.py "$D/feed1.zip" --transfer --details
"$D/env/bin/python" -I experiments/pursuit_rate.py "$D/feed1.zip" --transfer --recording --details
```

[Plan and changes](pursuit-rate-plan.md) · [Results](../theories/failed/pursuit-rate.md).
The last command checks the [S101C](../SOURCES.md#s101c-clock-comparison)
clock correction. Expect 27 unfinished July 1 cues, 75 + 127 revised
cases and .2793596 → .2755740 with tail .394. No minute file needed.
The original commands retain 294 development and 81 + 128 reserved series. Expected reserved
MSE .2776124 → .2744747 with tail .224. Each detail line gives B, its
history and A row keys, B clock seconds from deployment midnight, lead,
A peak Hz, observed log activity, C, update, shared adjustment and
squared error saving. The last two model checks are labeled post hoc.
The archive hash is checked before reading the CSV. The only manual
inputs are the cited clock and run times. An independent recount used
calendar datetimes, decimal seconds, sorted end-time lookup and augmented
least squares. All 503 selections, C values, updates and the recent-history
errors agreed to the reported precision.

For a direct check on [the minute archive](../SOURCES.md#s101c-clock-comparison)
using the same environment and D, run

```sh
curl -fsSL --retry 2 https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434262/Manuscript_mtab_etab.Rd -o "$D/Manuscript_mtab_etab.Rd"
"$D/env/bin/python" -m pip install rdata==1.1.0 pandas==3.1.2 xarray==2026.12.0
"$D/env/bin/python" -I experiments/pursuit_origins.py "$D/Manuscript_mtab_etab.Rd" "$D/feed1.zip"
```

Expect 182a offset −282 s, 141/141 versus 21/141, and 186b
+5 s, 278/278 versus 264/278. The reader warns about POSIX time
classes and returns numeric seconds. The script checks the implied
origin on every minute against the reported offsets.

## May waveform audit

For [T03](../theories/current/may-boundaries.md) put the 27 May worksheets from [Other recordings](#other-recordings) and the [matching FLAC files](may-audio.sha256) from [S04](../SOURCES.md#s04-may-recordings) together under `$D/S04`. Use the same stems and skip the three duplicate excerpts. The script checks SHA-256. From the root with Python 3.14.8 run

```sh
python3 -m venv "$D/pulse-env"
"$D/pulse-env/bin/python" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 xlrd==2.0.2
"$D/pulse-env/bin/python" -I experiments/closing.py --may "$D/S04"
"$D/pulse-env/bin/python" -I experiments/boundary.py "$D"
```

The [plan](boundary-plan.md) fixes the windows and thresholds. Expect 12 eligible calls, eight abstentions, four annotation hits. At .70 expect zero triples in the four forecast windows, recovery of 2/3 marked triples in the matched set and 5/6 in the broader set. The sets overlap. Read each line as time in ms from the anchor and second-highest absolute normalized waveform match. An asterisk means a mark from another row within 2 ms. Row numbers include the header. Search uses the same two-pass fourth-order Butterworth bandpass on templates and candidates, no hand corrections. A separate computation with explicit sample windows and dot products matched all 19 searches and 19 shifted windows.

## The other voice's own timing

[T02 result](../theories/failed/recipient-clock.md) · [plan and later
diagnostics](recipient-clock-plan.md). Keep the [S01 dialogue
CSV](#start-with-one-file) and [27 S04 worksheets](#other-recordings)
in the external directory D above. Add only the [S19A
CSV](../SOURCES.md#s19a-retagged-deployment) below. Tested with Python
3.12.14. Run from the repository root.

~~~sh
mkdir -p "$D/retagged" "$D/audit"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/retagged/codas.csv"
python3.12 -m venv "$D/clock-env"
P="$D/clock-env/bin/python"
"$P" -m pip install numpy==2.3.5 scipy==1.17.0 xlrd==2.0.2
export OPENBLAS_NUM_THREADS=1
"$P" -I experiments/recipient_checks.py
"$P" -I experiments/recipient_clock.py "$D" --details > "$D/audit/clocks.txt"
"$P" -I experiments/recipient_forecast.py "$D" --details > "$D/audit/forecast.txt"
"$P" -I experiments/recipient_checks.py "$D" > "$D/audit/checks.txt"
"$P" -I experiments/recipient_audit.py "$D" "$D/audit/clocks.txt" "$D/audit/forecast.txt"
grep '^transfer delayed' "$D/audit/clocks.txt"
grep '^loss primary transfer' "$D/audit/forecast.txt"
grep -E '^(same|past|both) transfer' "$D/audit/checks.txt"
~~~

The first check uses no whale files. Expect nine synthetic delayed pairs
against nine at equal elapsed time for steady clocks, then nine against
0.25 with a changing pace and an imposed response. The remaining calls
check SHA-256 before parsing. Use the first S04 worksheet, Focal from
column two and first and last marked clicks from column five onward.
For CSVs use Whale, TsTo and the sum of positive intervals through
nClicks. Round each time or gap to integer nanoseconds. No manual
assignment. The one-second padding on either side is for rotations
only. With padded span L use shifts 5 + k(L−10)/200 s for k = 0…199.

- Expect 107 vs 74.705, then 97 vs 59.810 shifted and 93.02951
  age-matched on 396 opportunities. Each anchor row starts with date,
  recording, source row (header 1), other role, prior start category,
  exclusion and number of comparisons. Five groups give observed,
  rotated, same-age, nearest and filtered counts. Each group gives
  delayed all, delayed first, early all and early first. Missing
  controls print nan.
- Expect 543 later intervals and loss 3.18135, 3.17631 and 3.18354.
  Each bin row gives date, recording, current and next source rows,
  role, zero-based quarter, hit, fixed and true ending flags, then
  three probabilities. Loss lines end in each simpler model's loss
  minus the full model's loss. Positive favors the full model.
  Risk rows count marks, intervals, unclosed intervals, nonpositive
  gaps and gaps over ten seconds. Exposure rows list bins, hits,
  flagged bins, their hits and the three expected hit counts.
- On the same 396 opportunities expect 76.05858 for a random moment
  per interval and 59.85377 weighted by available time. With earlier
  comparisons only, expect 91 vs 83.70660 on 372 opportunities.

The [independent audit](recipient_audit.py) reads the same source files
and the two detailed logs. It imports none of the scoring scripts.
It checks 6,902 opportunities using direct time differences, rebuilds
the 54,425 forecast bins, refits the three primary models with Newton’s
method and separately integrates the random placements. Expect all
labels to match and the maximum probability difference to be below
0.00001. The date loss tolerance is 0.000001. Keep assertions enabled.

## Coda and first-click clocks

[T-126](../theories/current/coda-sonar.md) · [Plan and checks](coda-sonar-plan.md).
In external D put the 12 [Haifa](../SOURCES.md#s62r-remote-codas) WAV and
XLS pairs under Remote, as in [coda-sonar.sha256](coda-sonar.sha256).
Use the original files without spreadsheet conversion. Add the
[IPI workbook](../SOURCES.md#s120-dominica-pulse-intervals) at the root of D.
Tested under Python 3.14.8 and libsndfile 1.2.2.

```sh
curl -fLsS https://raw.githubusercontent.com/Project-CETI/Predicting-Mesoscale-Movements-of-Sperm-Whale-Units-in-the-Caribbean-Through-Social-Dynamics/547f93d41a4d0c8fc4fa2dc1bd36a9dd1d3aef0c/IPI_dataset.xlsx -o "$D/IPI_dataset.xlsx"
python3 -m venv "$D/sonar-env"
P="$D/sonar-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 openpyxl==3.1.5 xlrd==2.0.2
"$P" -I experiments/coda_sonar.py "$D" --split dev --details --diagnostic
"$P" -I experiments/coda_sonar.py "$D" --split reserve --details --diagnostic
```

Expect 0 and 165 raw forecasts, none with verified clocks. Only
CETI23-225 passes the separate crop check (20 s, 86/92 odd wins,
56 shared peaks). Each case gives March day, name, IPI sheet, three
IPI rows, recent and older coda rows (zero absent), next gap in ms,
outcome, probabilities, no shared marks, stable phase IPI and clock
flags. Match lines give file, sheet, IPI row, coda row and click,
absolute difference in ms, equality and both sample indices. Reuse
lines for the 20 s diagnostic give IPI row, coda row and click,
excerpt time, signed difference in ms, both filtered and both raw
sample indices. Rows include any header, samples start at zero.

A separate calculation read PCM with the standard wave module,
bounded coverage by exhaustive windows, evaluated the 165 triples
with exact fractions and checked all 164 rotations. A direct-form
filter with explicit sample windows matched the odd and even counts
on 225 at 0 and 20 s and all 56 pairs of raw and filtered peaks.
No manual selection or audio export.

## Azores turns

[T-117](../theories/failed/azores-turn.md) · [Plan](azores-turn-plan.md).
Put [S01](../SOURCES.md#s01-dominica-dialogues) dialogues and all 27
[S04](../SOURCES.md#s04-may-recordings) first sheets from
[Other recordings](#other-recordings) under external D following
[inputs.sha256](inputs.sha256). Add [S19A](../SOURCES.md#s19a-retagged-deployment)
and [S117A](../SOURCES.md#s117a-azores-audit) as below. Tested with
Python 3.14.8. The last two commands add the optional soundtrack
check (1.10 GB). All hashes are checked on read.

```sh
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/dswp-2014-2016-retagged-maor-2025.csv"
curl -fLsS 'https://osf.io/download/y3htf/?version=1' -o "$D/Aco_audit_case1.csv"
python3 -m venv "$D/turn-env"
"$D/turn-env/bin/python" -m pip install numpy==2.5.5 scipy==1.18.1 av==19.1.0 xlrd==2.0.2
"$D/turn-env/bin/python" -I experiments/azores_turn.py "$D" --details
curl -fLsS 'https://osf.io/download/fvwcd/?version=1' -o "$D/Case1.mp4"
"$D/turn-env/bin/python" -I experiments/azores_turn.py "$D" --audio
```

Expect 1,582 and 21 forecasts with savings −.0183766 and −.0325946.
Each case gives day, file, anchor and next row including header, seconds
apart, roles (1 = focal), history rows, four probabilities in report
order and saving. The first soundtrack pass stopped because 62 one-tick
steps break exact continuity at 44.1 kHz. Filter the decoded signal
continuously and bin peaks by frame presentation times without padding.
Expect .656, .607, .828 in offset order 0, −1, +1 seconds. A separate
backward search and exact fractions reproduced every selection, role
and probability within .000000051. A whole-signal direct-form filter,
separate window selection and rank statistic matched all three results.

## Pulse repeat

[T-192](../theories/failed/pulse-repeat.md) tests a warning on two
different IPI fields from the ones that produced it. Run with Python
3.11+ and the standard library from the repository root. The script
verifies both SHA-256 values against the pinned releases of
[Sharma et al., S01](../SOURCES.md#s01-dominica-dialogues) and
[Assayag et al., S19A](../SOURCES.md#s19a-retagged-deployment).

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S01" "$D/S19A"
A="$D/S01/sperm-whale-dialogues.csv"
B="$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$A"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$B"
python3 -I experiments/pulse_repeat.py "$A" "$B" --details
python3 -B -m unittest discover -s experiments -p 'test_pulse_repeat.py'
```

Start from 2,442 S01 calls in 98 REC labels on the seven
[planned tags](pulse-repeat-plan.md). Of 2,253 consecutive triples
exclude 1,389 other role patterns, five ties and eight returns over
16 seconds. Of 851 candidates, 287 lack a matching REC and decimal
start for at least one A and seven lack valid opening IPIs. No
ambiguous links, first-gap mismatches or unseen second clicks remove
additional cases. Require a unique match on each end, identical
positive first gaps and IPI fields in [1, 7] ms. Of 557 decisions,
421 abstain at or below 0.10 ms. For scoring, both versions must
reach click four with matching positive second and third gaps and
valid IPIs in slots 3 and 4. Of 421 unflagged cases, eight are short
and six fail gap agreement, leaving 407 potential controls alongside
the 127 scorable warnings.

Expect 60/127 hits from 136 warnings, 54/115 with substitutes,
29/57 without reuse, 23/45 with stable openings and 21/34 with strict
marks. The [post hoc direction check](pulse-repeat-control.md) gives
44/65. All five tests should pass. No manual choices. The optional
`--details` lists each S01 endpoint pair, its status, both changes
when measurable, substitute hits/count for scored warnings and the
[#176](https://github.com/DenisSergeevitch/whales2human/pull/176)
disagreement marker. Row numbers start at one after the header.
The script checks the earlier 144-window digest, 75 full matches and
27 distinct disagreements only after scoring. A pulse difference alone
cannot justify changing a caller label.

## Remote voice test

[T-166](../theories/failed/remote-voice.md) · [Plan](remote-voice-plan.md) ·
[Post hoc checks](remote-voice-check.md) · [Code](remote_voice.py).
Python 3.11+ standard library, tested with 3.14.7. From the repo root,
place the two releases from [S19A](../SOURCES.md#s19a-retagged-deployment)
and [S58B](../SOURCES.md#s58b-spectral-labels) outside the checkout.
The script verifies both SHA-256 hashes. No manual matching.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D"
f=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$f" -o "$D/$f"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/coda-vowel-phonology/be751b8761c87813754dba10ad7068a9e71367c0/codamd.csv -o "$D/codamd.csv"
python3 -I experiments/remote_voice.py "$D"
python3 -I experiments/remote_voice.py "$D" --later --details > "$D/voice.txt"
```

Expect 9/18 recovered and 43/79 falsely named in development, then
0/19 and 9/16 on the historical replay. The full reference library
can return only ATWOOD and FORK. `flow` counts first exclusions.
An omitted key is zero. Rates weight contributing dates equally.
Dashes denote no prediction or an undefined rate.

`case` gives date, receiving and focal S19A rows (header = 1),
checked name, enrollment flag, three-click prediction, nearest,
first click only, source view, correct name removed, prior dates
only, tight match and missing IPI flags. Compare the prediction
with the checked name when enrolled and with a dash otherwise.
`focal_case` gives date, focal row, checked name, enrollment and
prediction. `rival` lists closest library entries and distance.

**Optional Italian check.** Transcribe Tables 1–2 of the
[Pace et al. poster](../SOURCES.md#s166i-italian-photo-identification)
into `$D/poster_ipi.txt` as 90 whitespace-separated rows, no header,
one line per click. Keep only year, name (Norma or Brunone), selected
click number and IPI in ms. Decimal commas and points both work.
Ignore averages. The code checks a normalized digest. Run

```sh
python3 -I experiments/remote_voice.py "$D" --italy
```

Expect 15 single and 455 triple abstentions per held animal-year.
The two final columns give forced-nearest hits and false names
after removing the true template. The same 15 clicks supply each
set of 455 triples.

## Early entry

[T-108](../theories/failed/early-entry.md) · [Plan and checks](early-entry-plan.md).
Put the [S01](../SOURCES.md#s01-dominica-dialogues) dialogues,
[S05](../SOURCES.md#s05-birth-encounter) Haifa annotations and
[S04](../SOURCES.md#s04-may-recordings) first sheets from
[Other recordings](#other-recordings) under external D following
[inputs.sha256](inputs.sha256). Place the matching mono FLACs in
`D/S04` using [these stems](early-audio.sha256). Only sw140b_Coda_11
and sw143a_Coda_4 are opened. Add the [S19A](../SOURCES.md#s19a-retagged-deployment)
file below. Tested with Python 3.14.8.

```sh
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/dswp-2014-2016-retagged-maor-2025.csv"
python3 -m venv "$D/early-env"
"$D/early-env/bin/python" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 xlrd==2.0.2
"$D/early-env/bin/python" -I experiments/early_entry.py "$D" --details
```

Expect 433 development and 108 transfer rows, Brier savings −.0009315
and +.0004855. A case line gives date, recording, anchor, next start,
last qualifying entrant (row numbers include the header), outcome,
history and updated probabilities, both with phase, older placebo
probability and saving. Audio lines give A and B rows, outcome, gain,
within and across similarities. No manual peak choices. A separate
scan with explicit triples and Newton updates reproduced the row
sets and all five probabilities to .0000002 on 2,513 cases including
both birth versions. The first independent parser assumed a gap on
every row and stopped at a singleton. Retaining that onset agreed
with the primary code. Independent sample-by-sample peak searches
and dot products reproduced the four similarity values.

## Newborn contact

[Plan](newborn-contact-plan.md) · [Results](../theories/failed/newborn-contact.md) ·
[S237M](../SOURCES.md#s237m-newborn-contacts) and [S05](../SOURCES.md#s05-birth-encounter).
Run from the root with an empty external directory D. Python 3.14.8.

```sh
python3 -m venv "$D/contact-env"
P="$D/contact-env/bin/python"
"$P" -m pip install pymupdf==2.3 openpyxl==3.1.5
curl -fsSL --retry 2 'https://nul.repository.guildhe.ac.uk/id/eprint/2887/1/Science_Maalouf_sperm-whale-birth-nonkin-cooperation.pdf' -o "$D/birth-accepted.pdf"
curl -fsSL --retry 2 'https://pmc-oa-opendata.s3.amazonaws.com/PMC13022504.1/41598_2025_27438_MOESM1_ESM.xlsx' -o "$D/birth.xlsx"
"$P" - "$D" <<'PY'
import csv, openpyxl, sys
from pathlib import Path
root = Path(sys.argv[1])
book = openpyxl.load_workbook(root / "birth.xlsx", read_only=True, data_only=True)
with (root / "Haifa.csv").open("x", encoding="utf-8", newline="") as out:
    csv.writer(out).writerows(book.active.iter_rows(min_row=2, values_only=True))
book.close()
PY
"$P" -m experiments.newborn_contact "$D/birth-accepted.pdf" "$D/Haifa.csv" --curve --details
```

Expect 599, 424 and 118 colored points plus 309, 71 and 86
unavailable points. Use PDF page 30, foreground panel S8D, filled
markers only. Their first path point lies 0.163 pt below the
center (0.326 for missing). Use the 0 and 5 ticks at y 236.422
and 194.624 pt from the top. The three panels share the minute
scale. The code checks every foreground line endpoint against
markers, with maximum discrepancy 0.0131 pt. No manual matching.

Expect 132 visible triples and 105 nominal forecasts. The 16 fast
updates break even. Case lines give seconds relative to delivery,
the panel reference tick, three counts in sixths, recording, CSV
row counting the header, fast flag and saving in 24ths of a contact.
Shift lines give seconds, forecasts, fast forecasts and mean saving.
Sixty of 121 common shifts improve on History.

A separate pypdf 7.4.2 check read the strokes in the decoded PDF stream
in bottom-up coordinates. Using the 4 and 12 minute ticks in the
first panel and 24 and 33 in the second, an exhaustive nearest-time
search and positional CSV parsing recovered all 105 rows and count
triples, 1,947 error units for each rule (History and Fast), the
shift range and the adverse example.

## Next opening

[PR #5](https://github.com/DenisSergeevitch/whales2human/pull/5) uses the [S01](../SOURCES.md#s01-dominica-dialogues) dialogue CSV from [Start with one file](#start-with-one-file) and all 27 [S04](../SOURCES.md#s04-may-recordings) worksheets from [Other recordings](#other-recordings) under the external directory `D`. The script verifies their hashes. No audio or manual reassignment is needed. From the root with Python 3.11+ run

```sh
python3 -m venv "$D/gap-env"
"$D/gap-env/bin/python" -m pip install xlrd==2.0.2
"$D/gap-env/bin/python" -I experiments/next_gap.py "$D" --details
```

[Expected scores](../theories/failed/latest-gap.md) after the source audit are 213 returns at 46.4600 and 34.9210 ms (216 alternate). The script first prints 47 candidate links with 90 flagged rows across tags, then both original runs, both audited runs and the two unchanged May runs. Original scores are 215 returns with context and updated errors of 44.3280 and 32.8560 ms, then 61 May returns at 37.1698 and 44.6194 ms. Details include row numbers (header = 1), unscored issues, time from A2 to B1 and all errors. The [plan](next-gap-plan.md) includes the secondary checks. Only the first eligible cue after the previous wearer start counts, even when the five seconds elapse unscored. A separate recount by grouping on the next wearer start and computing errors directly from the five locators agreed across the four runs.

## Spectral entry test

[Plan](spectral-entry-plan.md) · [analysis](spectral_entry.py) · [results](../theories/current/spectral-entry.md).
Set `D` outside the checkout. Put eight [S06 v2](../SOURCES.md#s06-depth-and-posture)
sensor files under `$D/S06`. Use `sw14_106aprh10.mat` and corresponding
files for 14_114b, 14_119b, 15_061b, 15_078a, 15_085a, 15_090a and
16_103a. Download the [S19A](../SOURCES.md#s19a-retagged-deployment)
and [S58B](../SOURCES.md#s58b-spectral-labels) tables as follows.
All inputs are SHA-256 checked. Tested on Python 3.14.8.

```sh
f=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$f" -o "$D/$f"
for f in codamd.csv codasp.csv; do
  curl -fLsS "https://raw.githubusercontent.com/Project-CETI/coda-vowel-phonology/be751b8761c87813754dba10ad7068a9e71367c0/$f" -o "$D/$f"
done
python3 -m venv "$D/spectrum-env"
P="$D/spectrum-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
"$P" -I experiments/spectral_entry.py "$D" --details
```

Expect 464 manual forecasts, development savings −.000420, transfer
unavailable. Automatic selection gives 407 plus seven, savings −.000939
and +.001589. Each trial line reports tag, recording, S19A rows
(count the header), manual and automatic categories, type, seconds
from anchor end to next start, observed switch, baseline and updated
probabilities and Brier saving.

## Spectral changes between clicks

[T-215](../theories/failed/spectral-change.md) · [Plan](spectral-change-plan.md)
· [Scorer](spectral_change.py). From the repository root use
Python 3.14.7 with NumPy. The tag check also uses xlrd and
SoundFile (libsndfile 1.2.2). Read the [S19A](../SOURCES.md#s19a-retagged-deployment),
[S58B](../SOURCES.md#s58b-spectral-labels), [S182C](../SOURCES.md#s182c-click-spectra)
and [S04](../SOURCES.md#s04-may-recordings) credits and terms.
Keep originals outside the checkout. Both modes verify SHA-256.

```sh
D="$HOME/whales2human-inputs/T215"
mkdir -p "$D"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.3 soundfile==0.14.0 xlrd==2.0.2
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/dswp-2014-2016-retagged-maor-2025.csv"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/coda-vowel-phonology/be751b8761c87813754dba10ad7068a9e71367c0/codamd.csv -o "$D/codamd.csv"
curl -fLsS https://osf.io/download/eqvt5/ -o "$D/clickspec.csv"
"$P" -I experiments/spectral_change.py "$D" --details
"$P" -I experiments/spectral_change.py "$D" --later --details
```

Expect PTD 19/295 right and 43/651 outsiders named on development,
then 1/87 and 19/135. Scores .5072 and .4243 vs PTS .5253 and
.3789. The two `force` columns use full PTD and PTS without
the rejection cutoff. `detail` gives day, tag, S19A CSV
row (header is 1), coda number, credited name, enrollment and
guesses (`-` means unknown). An empty stratum gives `nan`.

The simultaneous test runs separately. From the linked S04 folders,
place both .xls and .flac files for sw140a clips 2, 3, 15, 16 and
sw140b 19, 21, 26 directly in D, using the [14 original names](spectral-change.sha256).
Include the overlapping views that the launch study omitted.
No hand pairing or other manual decisions.

```sh
"$P" -I experiments/spectral_change.py "$D" --tags --details
```

Expect 9 + 13 links. For `roles primary D R/X` expect 3/4,
median .985702, and for `blind primary D R/X` 6/10, median .995284.
`link` gives files, rows, focal flags, length, maximum gap discrepancy
and offset residual in 60 kHz samples. `pair` gives panel, files,
two linked row pairs, near-clipping flag, window rule, feature,
true, swapped and within-tag distances, then R/X and R/C. Rows
include the header. A clipped pair cannot enter `clean` and an
empty variant has no score line.

## Sustained order

[T02 · lead runs](lead-runs/README.md) tests the next two pairs after
a switch, revisits the earlier entry forecast and audits source assignments
on two receivers and in audio. [Verdict and limitations](../theories/failed/sustained-lead.md).

## Alternating voices

[Plan](alternating-voices-plan.md) · [replay](alternating_voices.py) · [results and limits](../theories/current/alternating-voices.md) · [PR #176](https://github.com/DenisSergeevitch/whales2human/pull/176).

Use [S01](../SOURCES.md#s01-dominica-dialogues) from [Start with one file](#start-with-one-file) and the [S19A table](https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv) credited in [SOURCES](../SOURCES.md#s19a-retagged-deployment). Save the original files outside the checkout under `D`. Python 3.11+ standard library, tested on 3.12.16.

```sh
python3 -I experiments/alternating_voices.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" --details
python3 -B -m unittest discover -s experiments -p 'test_alternating_voices.py'
```

Both file hashes and the 144 scored row tuples from [#24](https://github.com/DenisSergeevitch/whales2human/pull/24) are checked. No other branch, network or manual assignments are required. Expect 75 matched, 17 supporting the recorded grouping, 36 disagreements and 22 unresolved. Neither control grouping passes in any window. The callers remain unidentified. With `--details` each line starting with `cue` gives the S01 data row of the third call, link status, then grouping and classification for full and early medians. A dash indicates no usable measurement.

## Same or different caller

[T-158](../theories/current/partner-switch.md) · [Plan](partner-switch-plan.md) ·
[Post hoc checks](partner-switch-check.md) · [Code](partner_switch.py).
Python 3.11+ standard library, tested with 3.14.7. Use an external
`D` as in [Start with one file](#start-with-one-file). Only the two
CSV files below are needed for development. For transfer also download
the original [S05](../SOURCES.md#s05-birth-encounter) Haifa CSV as
`$D/S05/Haifa_annotations.csv`. No manual labeling. The script checks
the [S19A](../SOURCES.md#s19a-retagged-deployment),
[S58B](../SOURCES.md#s58b-spectral-labels) and S05 hashes.

```sh
mkdir -p "$D/S05"
f=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$f" -o "$D/$f"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/coda-vowel-phonology/be751b8761c87813754dba10ad7068a9e71367c0/codamd.csv -o "$D/codamd.csv"
python3 -I experiments/partner_switch.py "$D"
python3 -I experiments/partner_switch.py "$D" --transfer --details > "$D/partners.txt"
```

Expect no direct tag contrasts. Mean same vs other absolute errors
in ms are 35.283758 vs 40.355607 on 24 development comparisons.
The additional 2016 tag gives zero and the birth recording gives
57.446976 vs 55.022042 on 528. The last-answer exclusion leaves
13 and 498. Of 76 pairs passing the strict clock check, just
`sw078c001_780` rows 1478 and 1480 have two different local numbers.

- `credit` reports cross-tag links. `label_audit` gives pair counts
  per date, with absent keys zero. `split` lists each role conflict
  and a close-pair flag. `clock` gives shift (s), receiving REC, two
  receiving and two focal rows, split flag, other link count and
  absolute residuals (ms). All rows include the header as row 1.
- `flow` reports exclusions before matching. In `selection`, prior,
  neither, only_same, only_other, unassigned and scored are mutually
  exclusive. Pulse and reuse checks describe scored cases.
- Each `case` gives test, date, REC, current A and B rows, last B,
  same A and B, other A and B, target, four predictions then four
  absolute errors (same, other, closest, repeat B) in ms. A miss
  versus the other role has first error greater than second. Last
  four flags indicate no recency advantage, 20 ms match, 500 ms
  margin and pulse check (unavailable at birth). No model fitting.

## Rhythm reciprocity

[T-310](../theories/current/reciprocity.md) tests matching directions
of rhythm change. Set `D` and obtain [S01](#start-with-one-file) as above.
Add the [S19A](../SOURCES.md#s19a-retagged-deployment) file.
Use Python 3.12 with NumPy 2.3.5 and new output paths outside the checkout.

```sh
mkdir -p "$D/S19A"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S19A/retagged.csv"
python3 -IB experiments/test_reciprocity.py
python3 -IB experiments/test_rhythm_exchange.py
python3 -IB experiments/reciprocity.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/retagged.csv" --out "$D/turns-run"
python3 -IB experiments/rhythm_exchange.py "$D/S01/sperm-whale-dialogues.csv" > "$D/exchange.json"
```

Expect eight passing tests. The [original comparison](reciprocity-plan.md)
gave 112 rotatable turns in 21 blocks, 48.71% concordance against 45.62%
by date (upper tail 0.2626). Concordance and mirrored change were
inconclusive. Direct copying and a later [exchange test](exchange-plan.md)
failed. No manual matching. Keep all detailed outputs private.

## Paired opening test

[Plan](paired-opening-plan.md) · [analysis](paired_opening.py) · [results](../theories/current/paired-opening.md).
Use an external directory `D` with [S01](#start-with-one-file) and
the 27 [S04](#other-recordings) sheets above. Put the [S19A](../SOURCES.md#s19a-retagged-deployment)
file directly in `D`. For the second run add [S05](#other-recordings)
and copy the 33 paired [S62R](../SOURCES.md#s62r-remote-codas) original
WAV and XLS files to `$D/Remote`. Use the source files without spreadsheet
conversion or renaming. See the [additional checksums](paired-opening.sha256).
Tested with Python 3.14.8 and libsndfile 1.2.2.

```sh
f=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$f" -o "$D/$f"
python3 -m venv "$D/paired-env"
P="$D/paired-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 xlrd==2.0.2
"$P" -I experiments/paired_opening.py "$D" --details
"$P" -I experiments/paired_opening.py "$D" --anonymous --details
```

Expect 174 development and 75 transfer pairs, savings −.004097 and
+.000627. The second run gives 23 and 213 remote pairs with two and
34 waveform passes respectively, and 2,203 birth pairs. Trial rows
give day, recording, A and B rows (one-based including any header),
roles (1 wearer, 0 pooled others, −1 unknown), lag, A and B gaps
in seconds, baseline and updated quick probabilities, and Brier
saving. Audio rows give recording, row pair, minimum within-series
and maximum between-series correlations. Remote sheets have no header.
## Positive control
[Positive control](../theories/failed/positive-control.md) tests the listener-response design on sperm whales exposed to sonar and killer-whale sounds. Standard library only.
mkdir -p "$D/S23"
curl -fLsS https://zenodo.org/api/records/5014421/files/spermwhale_sonar_state_series.csv/content -o "$D/S23/spermwhale_sonar_state_series.csv"
python3 -I experiments/positive_control.py "$D/S23/spermwhale_sonar_state_series.csv" --explore
The [plan](positive-control-plan.md) was frozen before any outcome. Expect 31 exposure and 4 control period starts; **1 exposure and 1 control scored**; verdict *FAILS* for both outcomes. Lines after `EXPLORATORY` were added afterwards. They show 5 of 6 whales with a lower buzz share during exposure, and the looser design at **5 cues, O 4, E 1.93, p 0.0683**. A second implementation written only from the plan reproduced the planned counts.
## Type switching

[Plan](type-switch-plan.md) · [analysis](type_switch.py) · [result](../theories/failed/type-switch.md).
Uses the [S01](../SOURCES.md#s01-dominica-dialogues) dialogue CSV and the
[S05](../SOURCES.md#s05-birth-encounter) Haifa CSV under the same external `D`.
Both are SHA-256 checked. Standard library only, Python 3.11+.

```sh
python3 -I experiments/type_switch.py "$D" --transfer
python3 -I experiments/type_switch.py "$D" --secondary
python3 -I experiments/type_switch.py "$D" --margin 0.2
python3 -I experiments/type_switch.py "$D" --alt
```

Each run first prints the post hoc cross-view screen (added after review, not
in the frozen plan): 58 role-1 links touching 109 rows. Expect 298 development
cases, a date-mean gain of −0.00383 bits and a future
placebo of +0.02810, with an MH log OR of +0.0385 and a rotation tail of .432.
S05 gives 319 cases, 33/82 vs 47/237 and a pooled gain of +0.00303. The later
S01 dates give 89 cases and +0.00586. `--secondary` gives 298 cases and
+0.00285, `--margin 0.2` 376 and −0.00158, `--alt` 265 and −0.01990. Add
`--no-screen` for the earlier version: 299 cases and −0.00379, S05 +0.00308,
later S01 93 and +0.00573, secondary +0.00291, margin 377 and −0.00156, alt
266 and −0.02007. Add `--details` for one `op` line per
case. Each line gives the date, recording, the `P_B`, `C_A` and `X_B` rows
(one-based with header), the cue, the future placebo, the outcome and the
baseline features. No manual decisions. After review, both codas of every
transition in the two history-rate features must have ended by `X_B` minus
the margin. No case changed, so all of the expected values above still hold.
Each run first prints a reconciled inventory. With `--transfer` expect
development 2,453 candidate codas = 298 retained + 2,155 excluded, S05
5,731 = 319 + 5,412 and later S01 592 = 89 + 503 (1 and 4 disputed role-1
credits; earlier version 299 + 2,154 and 93 + 499). The exclusions include
113, 200 and 11 ineligible `X_B` and 190, 96 and 69 first codas of a role.
These two counts were not reported in the first version.
## Voice marker audit
[Voice marker](../theories/current/voice-marker.md) checks the wearer label with each coda's inter-pulse interval. It reads the [Assayag et al. table](../SOURCES.md#s19a-retagged-deployment) and, for the S01 join and launch rows, the dialogue file. Standard library only. The upstream notebook is neither needed nor run.
mkdir -p "$D/S19A"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
python3 -I experiments/ipi_roles.py "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" --dialogues "$D/S01/sperm-whale-dialogues.csv" --explore
The [frozen plan](ipi-roles-plan.md) defines P1–P3. Expect delta **0.05 ms**, 19 tags with a signature, **329 links**, P2 **8/8 inconclusive**, a geometry median of **+0.0167 ms** and P3 **inconclusive** (7/8 strictly below the 10th percentile, 0.0583 ms). Lines after `EXPLORATORY` were chosen after seeing that result. E4 resolves the double credits: 37 on 29 April 2014 go to sw119b, 7 + 1 split on 31 March to sw090a, 6 on 1 April to sw091b. Only the last two dates are supported by voices known from other deployments. E3 and E5 flag W02 rows 2100 and 2152.
After the plan was frozen we found 342 click IPIs of `65535`, a missing-value code. The script drops them. `--literal` keeps them, as the plan reads. That changes three descriptive P1 counts and no verdict. One 54-click coda lists only 40 gaps; links use the gaps present. The second implementation reproduced every planned number. It counted the 9 links with a blank `Focal` (sw133b) separately, which gives 162 single-focal links instead of 171.

## Buzz peaks and pitch

[T-119](../theories/failed/buzz-peaks.md) · [Plan and correction](buzz-peaks-plan.md)
· [Clock check](buzz_clock_check.py) · [Forecast](buzz_peaks.py).
Use [S101B](../SOURCES.md#s101b-buzz-tables) Data Sheet 1 for the model.
Only the clock check needs [S148M](../SOURCES.md#s148m-norwegian-minute-records)
and the packages beyond NumPy. Both scripts check input hashes.
Tested on macOS with Python 3.14.7. Run from the repository root.

```sh
D="$(mktemp -d)"
curl -fsSL --retry 2 'https://public-pages-files-2025.frontiersin.org/articles/417124/file/Data_Sheet_1.ZIP/417124_supplementary-materials_datasheets_1_zip/1' -o "$D/buzz.zip"
curl -fsSL --retry 2 'https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434262/Manuscript_mtab_etab.Rd' -o "$D/Manuscript_mtab_etab.Rd"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 rdata==1.1.0 pandas==3.1.2 xarray==2026.12.0
"$P" -I experiments/buzz_clock_check.py "$D/buzz.zip" "$D/Manuscript_mtab_etab.Rd"
"$P" -I experiments/buzz_peaks.py "$D/buzz.zip" --details
"$P" -I experiments/buzz_peaks.py "$D/buzz.zip" --test --details
"$P" -I experiments/buzz_peaks.py "$D/buzz.zip" --compare-clocks --details
"$P" -I experiments/buzz_peaks.py "$D/buzz.zip" --test --details --attachment
```

The clock check recovers one origin per tag by subtracting elapsed
seconds from UTC in every minute row. Compare its `offset_s` with
`CORRECTION` in the scorer. Expect −7200, −7200, −7200, −282, 0, 0, +5
in printed tag order. Each of the last two columns sums the smaller
of the two counts of starts per minute, divided by the number of
covered buzz starts for that clock. Count only bins with known
`nBUZZ`, including their left edge and excluding their right edge.
For 186b expect 278/278 with the correction and 264/278 without it.

The first forecast command uses only 2005 (294 cases, peak slope
−.00179401). The second includes the two previously scored 2017
dates. Expect 202 test cases, context .01638285, peaks .01635811,
101 closer and 101 worse, rotation tail .316. The hindsight bounds
are 2.273664% and 0.000469%. The post hoc adjacency check has
37 cases, 23 closer and rotation tail .400.

Each `case` line gives clock shift in seconds (0 for primary), table
IDs for B, previous B and A, seconds since A ended, observed square
root of pitch variance, four forecasts and the last two squared errors.
`skip` gives the first failed check for a B row. Hours past 23 continue
from deployment midnight. For `case 0 sw17_182b_84` expect previous B
`sw17_182b_83`, A `sw17_182a_78`, 89.5 s and .07189672 vs .07190250.

`--compare-clocks` runs both selections. Each `donor` row gives the
shift, B, status, old and new A, and both ages on corrected clocks.
At shift zero expect 150 unchanged, 39 changed, 20 lost and 13 added
on test dates. The last command reproduces the [superseded run](https://github.com/ildarshidullin-png/whales2human/blob/8887e3012578096a57d7defc939191bed4618267/theories/failed/buzz-peaks.md)
(209 test cases, .01693465 vs .01694876, rotation tail .954).
Omit `--details` for summaries.

A separate Codex reconstruction used integer microseconds, SQL joins
and augmented least squares. All 496 corrected primary triples matched.
Outcomes and four forecasts agreed within 10⁻¹² at printed precision.
The attachment replay matched the original detailed output byte for
byte. These checks use the same recordings. The commands above run
the published analysis.
## Turn length

[Plan](turn-length-plan.md) · [analysis](turn_length.py) · [independent recount](turn_length_check.py) · [result](../theories/failed/turn-length.md).
Use the [S01 dialogues](#start-with-one-file) and the [S05](#other-recordings)
Haifa CSV under the same external `D`. Both are SHA-256 checked. Standard
library only. Tested with Python 3.12.3. The shuffle control and bootstraps take about 20 s.

```sh
python3 -I experiments/turn_length.py "$D" --sensitivity
python3 -I experiments/turn_length.py "$D" --details
python3 -I experiments/turn_length_check.py "$D"
python3 -I experiments/turn_length_labels.py "$D"   # post hoc label audit, also needs S19A
```

Expect 1,641 development candidates = 686 retained + 955 excluded
(audit: 0 earlier closed B runs skipped for still calling at `t0`; the same on S05),
date-mean saving −0.00077 (2/7 positive), shuffle p 0.9151, dominant
date dropped −0.00327, future placebo +0.00038 against cue −0.00082 on 641,
date-cluster bootstrap interval −0.0707 to +0.3211 and date-then-segment
−0.1031 to +0.3467 (post hoc; the earlier version's segment bootstrap,
−0.0618 to +0.1572, is still printed and labelled as the earlier version). S05 gives 3,022 = 909 + 2,113,
segment-mean −0.00246 (0/17), with 906 of 909 A runs a single coda.
The recount prints the same counts and savings. Each `trial` line gives
date, segment, B's first S01 row (one-based with header), A and B roles,
B's previous run, A's run, B's run, local mean, codas ended in the last
60 s, A's next run (placebo, `None` if absent), both predictions and the
squared-error saving. No manual decisions.

The post hoc [label audit](turn_length_labels.py) (added in review of PR #161,
not in the plan, changes no score) also reads the SHA-256-checked
[S19A](../SOURCES.md#s19a-retagged-deployment) retagged CSV under
`D/S19A/`. Expect 43 of 2,491 development codas credited to two different
wearers on simultaneous tags (35 on 2014-04-29, 8 on 2015-03-31), including
rows 2092 and 2093 (own IDN 5560, sw090b001_3840 IDN 5151), and 3 of 686
retained targets touching them (all 2015-03-31). It then applies the
[#159](https://github.com/DenisSergeevitch/whales2human/pull/159) overlap rule
to S05 and should print 5,731 of 5,731 `SegmentWhale` labels reproduced in 17
recordings (3,969 label 1), 0 mismatches.
## Identity coda reply

[T-189](../theories/failed/identity-reply.md) uses [S19A](../SOURCES.md#s19a-retagged-deployment) (`dswp-2014-2016-retagged-maor-2025.csv`) and the [S05](../SOURCES.md#s05-birth-encounter) Haifa CSV under the external directory `D`, as `$D/S19A/` and `$D/S05/`. Both scripts check SHA-256 and use only the Python standard library. Neither needs manual decisions. From the repository root run

```sh
python3 -I experiments/identity_reply.py "$D"            # about 70 s with 2 x 1,000 shuffles
python3 -I experiments/identity_reply_check.py "$D"      # separate recount, no shuffles
```

Tested with Python 3.12. The [plan](identity-reply-plan.md) fixes the tags, eligibility, features and the four failure criteria. Expected output from `identity_reply.py`:

- Development reconciliation: 2,423 coda rows = 1,153 events + 1,270 excluded. That gives 599 scored 1+1+3 and 310 other triggers. The exclusions print "recipient already calling" (plan step 3: a start strictly inside the caller's coda) as 288 / 125 and the post hoc labelled "extra screen: active at t0 or starts at t0" as 19 / 26 (1+1+3 / other). The earlier version printed them merged as 307 / 151. On later dates the split is 55 / 37 and 7 / 10 (earlier merged 62 / 47).
- Leave-one-date-out: a date-averaged gain of −0.0007 that is positive on 4/7 dates, with negative coefficients in 0/7 folds. The shuffle 95th percentile is +0.0010, and 349/1,000 shuffles did at least as well.
- Without sw061b: −0.0015, with 360/1,000. Bound with unknowns at 10 s: −0.0012. `VERDICT: fails`.
- Later dates: gains of +0.0006, +0.0026, +0.0001 and +0.0026 on sw091b, sw100b, sw133b and sw134a. The development-fit coefficient is +0.0228.
- S05, printed as an annotation-consistency check only (not recipient evidence, see [#159](https://github.com/DenisSergeevitch/whales2human/pull/159)): a ratio threshold of 1.20 (2,334/2,423), 5,731 rows = 2,932 events + 2,799 excluded, and a recording-averaged gain of +0.0002, positive on 9/17. The earlier version gave 2,931 + 2,800 with Python 3.12 `sum` (2,930 with left-to-right addition). Both scripts now use `math.fsum(start, intervals)` rounded to 1 ns, with equal rounded times as ties (an end at t0 counts as finished), so counts no longer depend on the Python version. S19A results do not change.
- Wearer split (descriptive, post hoc correction after review): the disputed-credit screen across all S19A tag views finds 58 links touching 109 role-1 rows. It removes 3 scored sw090b events. Wearer-as-recipient medians are 2.667 / 3.022 s (n 170 / 131), and other-recipient medians are 2.487 / 2.679 s (n 428 / 177). The unscreened local-role split of the earlier version is still printed: 2.671 / 3.036 s (171 / 132) and 2.487 / 2.670 s (428 / 178). The post hoc leave-one-date-out without the screened events gives −0.0007, 4/7 positive and 0/7 negative coefficients.
- Planned-rule sensitivity (post hoc, printed last): only starts strictly inside the caller's coda exclude. Development: 2,423 rows = 1,198 events + 1,225 excluded, 615 / 329 scored. Leave-one-date-out −0.0005, positive on 5/7, negative coefficients 0/7, shuffle 95th percentile +0.0010 and 343/1,000. Without sw061b −0.0014 (349/1,000). Bound −0.0010. `planned-rule criteria: fails (a False; b True; c False; d False)`. Later dates +0.0002, +0.0027, −0.0000 and +0.0012 (coefficient +0.0194). S05 3,103 events, +0.0003 on 10/17. The checker prints the same split as `already_*` and `extra_*` columns and repeats the planned-rule counts and leave-one-date-out (−0.00048, 5/7).

`--details` lists every development event with its S19A row (header = 1), roles, label and latency or `unknown`. The checker prints the same per-tag counts and mean absolute errors to five decimals.

## Time to the next buzz

[T-127 result](../theories/failed/search-time.md) · [Plan](search-time-plan.md)
· [Decision log](search-time-checks.md) · [Analysis](search_time.py)

Run from the root using a fresh external directory. Tested with
CPython 3.12.13 and NumPy 2.4.6. The script checks the
[S101B](../SOURCES.md#s101b-buzz-tables) archive digest and reads only
the buzz CSV. The [S95T](../SOURCES.md#s95t-norway-deployment-clocks)
and [S101T](../SOURCES.md#s101t-paired-tag-times) attachment labels and
UTC experiment windows are in the original plan. The default applies
[recording offsets](../theories/failed/search-time.md#recording-origins)
before selecting any pair. No manual matching required.

```sh
D="$(mktemp -d)"
curl -fLsS --retry 2 'https://public-pages-files-2025.frontiersin.org/articles/417124/file/Data_Sheet_1.ZIP/417124_supplementary-materials_datasheets_1_zip/1' -o "$D/feed1.zip"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.4.6
"$P" -I experiments/search_time.py "$D/feed1.zip" --test --details
"$P" -I experiments/search_time.py "$D/feed1.zip" --test --details --attachment
"$P" -I experiments/search_time.py "$D/feed1.zip" --compare-clocks > "$D/pairs.csv"
cmp "$D/pairs.csv" experiments/search-time-pairs.csv
```

Omit `--test` for 2005 only and `--details` for summaries. Expect
251 training cases and 50 and 84 test cases. Context and pace losses
are 1.02043887 and 1.08584651 in training, 2.04953054 and 2.16587545
on 182, 1.95648492 and 1.97220127 on 186. The superseded
`--attachment` run gives 2.55306639 and 2.75834081 on 58, then
1.94858395 and 1.96323553 on 84. Each `trial` line gives source
keys for B, A, previous B, previous A and next B, then the earlier-order
flag, uncapped observed wait, H, C, F and opposite forecasts in seconds,
and C minus F squared log error. Negative means the update hurt.
Shifts are milliseconds. Groups continue through midnight.

The [comparison CSV](search-time-pairs.csv) joins by B across both
clocks. It covers the 142 original forecasts and nine additions.
The first lead uses the original clock. The next two re-time the old
A end relative to B start and B end, even for lost forecasts. Negative
means A finished later. The final lead uses the reselected A and
corrected B start. Exclusions refer to the clock missing that B.
`no_A` means no end in range and `A_history` means the selected
sender failed the preceding-buzz or period check.

For a spot check find `sw17_182a_39` and `sw17_182b_32` in the
CSV's first column. Subtract the preceding start and duration within
each tag from the current start. The gaps are 2.8 and 471.4 seconds.
With the corrected 289.2 s lead, the context forecast of 53.777197959
seconds becomes `(1 + 53.777197959) * (472.4 / 3.8)**0.1 - 1`, or
87.726 seconds. The next start (a_40) comes after only 1.4 seconds.

To verify all seven origins directly, reuse the [T-119 reader](buzz_clock_check.py)
on the [S148M archive](../SOURCES.md#s148m-norwegian-minute-records).
Only this check requires the extra packages.

```sh
curl -fsSL --retry 2 https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434262/Manuscript_mtab_etab.Rd -o "$D/Manuscript_mtab_etab.Rd"
"$P" -m pip install rdata==1.1.0 pandas==3.1.2 xarray==2026.12.0
"$P" -I experiments/buzz_clock_check.py "$D/feed1.zip" "$D/Manuscript_mtab_etab.Rd"
```

Expect −7200 s on all three 199 tags, −282 s on 182a and +5 s on
186b, zero elsewhere. A second implementation using decimal UTC times,
SQL joins and QR least squares reproduced the corrected matches,
waits, order flags, forecasts and rotation counts. It checked the
weight bound and the old and new assignments in the comparison CSV.
These checks use the same observations. The commands run the published
implementation only.

## Listener identity

[Plan and Revision 1](listener-identity-plan.md) · [scorer](listener_identity.py) · [check](listener_identity_check.py) · [result](../theories/failed/listener-tempo.md).
[T-26](../theories/failed/listener-tempo.md) asks whether a tag wearer's reply delays on other days improve the forecast of its reply delay today. It uses both [S01](../SOURCES.md#s01-dominica-dialogues) files, standard library only. Both scripts check the SHA-256 values.

```sh
python3 -I experiments/listener_identity.py "$D/S01/sperm-whale-dialogues.csv" "$D/S01/DominicaCodas.csv" --no-reply-yet
python3 -I experiments/listener_identity_check.py "$D/S01/sperm-whale-dialogues.csv" "$D/S01/DominicaCodas.csv" --no-reply-yet --oracle
```

**Revision 1, the forecast** (requested in review, written after the original outcome was known). Replies must start strictly after the incoming end (delay > 0) and within 10 s, so the score conditions on a marked reply from the wearer. The scorer runs in about 4 s. Expect `drop_already_replied 248`, `drop_reply_disputed 8`, `abstain_horizon 5`, `eligible 351`, then 9 tag-dates with 344 turns, Fork's gains **+0.000, +0.000 and +0.056 s**, **T = +0.0188 s** against 0.0743, **p = 20/63 = 0.3175** and `REVISED PRIMARY VERDICT: IDENTITY ADDS NOTHING (fail)`. The power check gives oracle T +0.0557 with 5/63, and the sensitivity block gives T −0.0040 to +0.0289. The reused-date shuffle gives p = 6727/10000. The checker runs in about 11 s and prints `eligible 351`, `T = 0.0188 threshold 0.0743`, `>=T 20, p=0.3175`, `S = -0.0383, positive 4/7`, `p=0.6713` and oracle `5 / 63`. Its revised path was added by the agent that wrote the revision, so it checks consistency only.

**Original frozen plan, now a retrospective comparison of signed delays.** Omit `--no-reply-yet`. 244 of its 595 replies had started before the decision time. Expect **595 eligible turns** on 11 development tag-dates from 9 whales, Fork's gains **−0.019, −0.017 and −0.062 s**, **T = −0.0326 s**, **p = 81/129 = 0.6279** and `PRIMARY VERDICT: IDENTITY ADDS NOTHING (fail)`. The label shuffle gives p = 9647/10000. `--followup` adds the exploratory checks written after that verdict without changing the planned output. With `--details`, the same-cue secondary prints the median delay to Pinchy's (+2.411 s, n 24) and Fork's (+2.554 s, n 5) next codas. The checker without `--no-reply-yet` prints `eligible 595`, `T = -0.0326 threshold 0.0840`, `>=T 81, p=0.6279`, `S = -0.1623, positive 2/10`, `p=0.9675` and, with `--oracle`, `T 0.0195`, `38 / 129` and `29/129`. A checking agent wrote that path from the frozen plan before reading the scorer.

`--details` lists every turn and exclusion by CSV line number, header = line 1, in either mode. Wearer names come from the closest-row join described on the result page. Cross-tag credits use a clock offset estimated from the data. No step is manual.
## Vowel and movement

[Plan](vowel-move-plan.md) · [analysis](vowel_move.py) · [results](../theories/failed/vowel-move.md).
Requires NumPy and SciPy in an isolated environment (tested with Python 3.12).
Uses the [S19A](../SOURCES.md#s19a-retagged-deployment) table in `$D/S19A`, the
[S58B](../SOURCES.md#s58b-spectral-labels) `codamd.csv` and `codasp.csv` in `$D/S58B`,
`DominicaCodas.csv` from [S01](../SOURCES.md#s01-dominica-dialogues) in `$D/S01` (dates only), and twelve
[S06 v2](../SOURCES.md#s06-depth-and-posture) sensor files in `$D/S06`:
`sw14_119a/119b`, `sw15_078a/078b/078c`, `sw15_090a/090b`, `sw15_091a/091b`
(`prh10.mat`), `sw16_133aprh10.mat` and `sw16_133bprh13.mat` (12.5 Hz).
The script checks every SHA-256. The Mendeley web links sit behind a browser
check, but the public API returns a direct link:

```sh
api=https://data.mendeley.com/public-api/datasets/msvscjgtfp/files
curl -fsS "$api?folder_id=root&version=2" -o "$D/S06/files.json"
for f in sw14_119aprh10.mat sw14_119bprh10.mat sw15_078aprh10.mat sw15_078bprh10.mat \
         sw15_078cprh10.mat sw15_090aprh10.mat sw15_090bprh10.mat sw15_091aprh10.mat \
         sw15_091bprh10.mat sw16_133aprh10.mat sw16_133bprh13.mat; do
  id=$(python3 -I -c "import json,sys;print(next(x['id'] for x in json.load(open(sys.argv[1])) if x['filename']==sys.argv[2]))" "$D/S06/files.json" "$f")
  url=$(curl -fsS "$api/$id/file_downloaded?version=2" | python3 -I -c "import json,sys;print(json.load(sys.stdin)['url'])")
  curl -fsS "$url" -o "$D/S06/$f"
done
.venv/bin/python -I experiments/vowel_move.py "$D"            # primary, hand labels
.venv/bin/python -I experiments/vowel_move.py "$D" --auto     # automated labels
.venv/bin/python -I experiments/vowel_move.py "$D" --details  # adds every case
.venv/bin/python -I experiments/vowel_move_check.py "$D"      # independent recount
.venv/bin/python -I experiments/vowel_move.py "$D" --rounded  # earlier version (nearest sample)
.venv/bin/python -I experiments/vowel_move_check.py "$D" --rounded
```

Expect five clock offsets (119a/b −1870.161, 078a/c −2466.838, 090a/b
−1449.715, 091a/b −2000.202, 133a/b −109.238 s), 109 flagged role-1 rows,
and **832 candidates = 206 retained + 626 excluded** (304 no clock, 129
cross-view duplicate, 47 no label, 146 off-animal span, 0 sensor gap).
Sensor indexes are the last sample at or before t0 (141 retained cases
would read a later sample under nearest-sample rounding).
Primary date-mean saving −0.020231 m², positive on 2/4 dates, shuffle
p = 0.368, pooled −0.030945 with exchange bootstrap [−0.115130, +0.048415]
over 23 exchanges. Future placebo +0.004688 vs observed −0.013955 on 199
cases. Pre-t0 check −0.136968 (3/4 positive). Dropping 2015-03-31 and refitting
gives +1.836727 (3/3). Secondary +3.559293 deg² (3/4, post hoc p = 0.052).
`--auto`: 191 retained, primary −0.072024 (0/4, p = 0.950), dropping
2015-03-31 gives −3.630392, secondary −11.447506 (1/4, p = 0.978). The
independent recount prints the same per-date errors. The `sw15_078b`
file is checked but contributes no case because its pairs have no clock.

Earlier version (`--rounded`, nearest sample, could read up to one sample
after t0; superseded after review): primary −0.022552 (2/4, p = 0.404),
pooled −0.033669 [−0.117683, +0.044988], placebo +0.005946 vs −0.015173,
pre-t0 −0.150469, drop 2015-03-31 +1.911244, secondary +4.348321 (post hoc
p = 0.048); `--auto` −0.068728 (1/4), drop −4.146014, secondary −7.376923
(p = 0.932).

## Moved boundary

[T03](../theories/current/moved-boundary.md) rejoins neighboring rows and scores [W01](../discoveries/closing.md) again. It needs the [S01](../SOURCES.md#s01-dominica-dialogues) and [S05](../SOURCES.md#s05-birth-encounter) CSV files from [Other recordings](#other-recordings) and only the standard library. Tested with Python 3.11.9.

```sh
python3 -I experiments/moved_boundary.py "$D/S01/sperm-whale-dialogues.csv" "$D/S05/Haifa_annotations.csv"
```

The [plan](moved-boundary-plan.md) fixes the 600 ms threshold and the verdict. The script checks both files, stops unless it reproduces the launch scores, then prints each challenge and every flipped row. Expect gains of **+18.33** and **+24.00**, `Score rule alone: SURVIVES` and `Plan verdict: NO VERDICT`, because cutting at the 100 ms gap leaves W01 with 0/74 and 0/84 forecasts. Lines marked post hoc were added after scoring. Add `--details` for every forecast and its peers. The separate implementation from [#167](https://github.com/DenisSergeevitch/whales2human/pull/167) is under [Moved-boundary replay (T03)](#moved-boundary-replay-t03).

## Offbeat clicks

[T-186](../theories/failed/offbeat.md) uses the
[S19A retagged CSV](../SOURCES.md#s19a-retagged-deployment) and eight
[S06 v2](../SOURCES.md#s06-depth-and-posture) files from
[Jacobs et al.](https://data.mendeley.com/datasets/msvscjgtfp/2).
Keep the original names under `$D/S06`. Download
`sw14_106aprh10.mat`, `sw14_114bprh10.mat`, `sw14_119bprh10.mat`,
`sw15_061bprh10.mat`, `sw15_078aprh10.mat`, `sw15_085aprh10.mat`,
`sw15_090bprh10.mat` and, for transfer, [`sw16_103aprh10.mat`](https://elsevier.digitalcommonsdata.com/public-files/datasets/msvscjgtfp/files/7afdebfe-4510-4aac-b3ce-c891c653445e/file_downloaded).
[The scorer](offbeat.py) checks SHA-256 against [inputs.sha256](inputs.sha256)
and the S19A and 103a hashes in the script. Tested with Python 3.14.6.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S06"
curl -fLsS 'https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv' -o "$D/dswp-2014-2016-retagged-maor-2025.csv"
python3 -m venv "$D/offbeat-env"
P="$D/offbeat-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
"$P" -I experiments/offbeat.py "$D" --details > "$D/development.txt"
"$P" -I experiments/offbeat.py "$D" --transfer --details > "$D/transfer.txt"
```

The [plan](offbeat-plan.md) fixes the windows and tests. Expect **209/433**
wins, mean absolute error 1336.9104 to 1336.5087 ms across dates. For
103a alone expect **20/35**, 1235.0334 to 1226.5176 ms. The two
`matched rotation` lines with 5 wins each give 3.82700 ms saved.
`select` gives prefix dispositions. `case` gives each forecast with
source row (header = 1), sample index (zero-based), times and errors
in ms, pulse screen, disputed history and prior rise flags. `match`
lists the retrospective pairs. No hand selection.

To check the biggest transfer win, use CSV row 3116. Subtract the second
gap from the first and halve it to get −184.9798 ms. In 103a,
`floor(10 * (TsTo + ICI1 + ICI2))` is 36159. The highest three-sample
mean of pitch over indices 36160–36199 is centered at 36161. The
forecast shifts from 3900 to 3715.0202 ms against a target of 200.
For the two largest wins (3116 and 3153) compare pitch at indices
36153 and 82323 respectively with five samples earlier, then repeat
at 36159 and 82329. For the influence checks average the printed
`gain` column after excluding the two rows or each REC in turn.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).

## Opening gap change

Use the unchanged S01 file from [Start with one file](#start-with-one-file).

```sh
python3 -I experiments/gap_change.py "$D/S01/sperm-whale-dialogues.csv"
```

Expect 56 and 15 triples, then 42 and 13 with a 200 ms buffer.
[Report and controls](../theories/failed/gap-change.md) | [Frozen plan](gap-change.md)

For the separate five-date check use the same file.

```sh
python3 -I experiments/gap_change.py "$D/S01/sperm-whale-dialogues.csv" --multi
```

Expect no scorable dates under the two-wearer requirement. Excluding
all cross-tag matches leaves 24 triples (20 with the buffer). Equal-date
errors for repeat and halfway are 13.745 and 18.344 ms before the buffer.

## Hawaii pace

[Plan](hawaii-pace-plan.md) and [report](../theories/current/hawaii-pace.md).
Use Python 3.11+ (tested 3.14.7), NumPy 2.4.6 and SoundFile 0.14.0
(libsndfile 1.2.2). In Bash, with these dependencies installed, download
the six [NOAA S08](../SOURCES.md#s08-hawaiian-array) files outside the clone.

```bash
D="$HOME/whales2human-inputs/S08"
mkdir -p "$D"
while read -r digest file; do
  curl -fLsS "https://storage.googleapis.com/noaa-pifsc-bioacoustic/${file%%_*}_FLAC/$file" -o "$D/$file" || exit 1
done < experiments/hawaii-pace.sha256
python3 experiments/hawaii_pace.py "$D"
```

The script checks SHA-256, prints the full-rate counterexample audit,
then every forecast and all minute summaries. Each case gives three A
times, three B times and the target in 10 microsecond ticks from file
start, direction order, delay vectors and absolute errors in ms (B mean,
toward A, last B, rotated). Expect 1,264 October cases and 356 buffered,
zero in July. No manual labeling. To check metadata separately, use the
UTC intervals and sheets listed in S08.

## Buzz and depth

[Plan](buzz-depth-plan.md) · [Report](../theories/failed/buzz-depth.md) ·
[S23](../SOURCES.md#s23-norway-sonar-states) · [S95T](../SOURCES.md#s95t-norway-deployment-clocks).
Python standard library only. No manual assignments.

```sh
D="$HOME/whales2human-inputs/S23"
mkdir -p "$D"
curl -fLsS https://zenodo.org/records/5014421/files/spermwhale_sonar_state_series.csv -o "$D/spermwhale_sonar_state_series.csv"
python3 -I experiments/buzz_depth.py "$D/spermwhale_sonar_state_series.csv"
```

Expect 211 informative minutes with mean absolute errors of 40.5349 m
(shared) and 43.3892 m (cue). Cases print all single positives, including
low contrast. CSV row numbers count the header. Positive index 0 or 1
selects the other tags in alphabetical order. Hour 24 is midnight on the Table 1 scale.
Shifts are seconds added to the other clocks. Contrast and errors are in
metres. Positive gain favors the buzz adjustment.

For the [hour check](../theories/failed/buzz-depth.md#hour-labels), append --minus-two-hours
to the buzz_depth.py command. Only hour labels should change.

## Which next start

[Target clock](../theories/failed/target-clock.md) · [plan](target-clock-plan.md).
Use Python 3.11+ and the original linked files outside the clone.
The [manifest](lead-runs/inputs.tsv) gives direct download URLs and hashes.
Use the [Sharma et al. dialogue CSV](../SOURCES.md#s01-dominica-dialogues)
and [Assayag et al. retagged CSV](../SOURCES.md#s19a-retagged-deployment)
in full. The filenames below are local aliases. For May put the
23 sw140b and sw143a XLS files from [Gubnitsky et al.](../SOURCES.md#s04-may-recordings)
listed in [inputs.sha256](inputs.sha256) directly under `$D/S04`.

```sh
python3 -I experiments/target_clock.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/sw103a.csv"
# For the May extension, in an isolated environment
python3 -m pip install xlrd==2.0.2
python3 -I experiments/target_clock.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/sw103a.csv" --may "$D/S04" --rows
```

Expect 20 starts passed at both clocks, four only at A5 and four only
at 500 ms. Development losses .196864 and .180396, May 20 .175509 and
.187621. The last section rebuilds the development views from S19A.
No hand selections after the plan. Each row line gives view, recording,
anchor, entrant, target (header is row 1), fifth span, B lag in seconds,
first B strictly after A5 within the window (0 if absent), near-mark
flag, two history indicators, forecasts, target status at A5 and
(early, history loss, updated loss) or abstention at one second.
Guarded rows follow the main analysis. The alternate check retains
incomplete starts but omits their gaps from its mark totals.

Independent check for #270: instead of searching forward from A,
take consecutive focal starts in each REC. Use only the first
intervening row. Compare the next focal start with its first and fifth
clicks. A separate local recount with integer times and rational cell
probabilities matched 182 triples, 138 after the mark guard, and all
133 unguarded probabilities. The first check at 12 decimal places
truncated a May timestamp (sw140b_Coda_12, rows 4/7/6). Preserving
22 places removed the representation discrepancy. This checks the
same tables, not a replication. The published script uses Decimal.

## Buzz duration

[T-123](../theories/failed/duration.md) requires the original
[S101B Data Sheet 1 ZIP](../SOURCES.md#s101b-buzz-tables).
Save it as "$D/feed1.zip" outside the checkout. The
[S101T](../SOURCES.md#s101t-paired-tag-times) UTC times are transcribed
in the script. No manual pairing, extraction or extra packages.

```sh
python3 -I experiments/duration.py "$D/feed1.zip"
```

Each case gives older B, last B, A, target B IDs then absolute errors
in seconds for history, actual cue and average rotation. Near summaries
should give 6 and 5 targets with cue errors 2.62708 and 12.87000 s.
Guard repeats a subset. A singleton has no rotation (nan).

### Duration transfer

Use the same ZIP. [S95T](../SOURCES.md#s95t-norway-deployment-clocks)
starts and conservative overlap are built in. The last error column
uses the mean of the other durations in the ordered pair and subset.

```sh
python3 -I experiments/duration_transfer.py "$D/feed1.zip"
python3 -I experiments/duration_transfer.py "$D/feed1.zip" --backfill
```

Expect 36 far targets and cue MAE 4.14618 s. The second command
recreates the initial overlapping-cue substitution (37, 4.06824 s).

### Duration and motion

Use the same S101B ZIP with all three duration scripts together.

```sh
python3 -I experiments/duration_motion.py "$D/feed1.zip"
```

Motion rows give older B, last B, A and target B IDs, signed update
before flooring, guard membership and absolute errors for history,
cue and rotations. Expect 14, 25 and 47 targets with cue MAE .492506,
.235175 and .358753 m/s. Subsets reuse the original rotations.

Recording offsets from [S148M](../SOURCES.md#s148m-norwegian-minute-records)
are built in. The recording lead line gives date code, n, number below
30 seconds, number below zero and minimum with cue and target IDs.
For duration.py and duration_motion.py append --attachment for the
original scores or --strict to exclude nominal equality at 30 seconds.
The lead line appears in duration.py. The transfer script is unchanged.

## Timing risk

[T-156](../theories/failed/timing-risk.md) uses the unmodified
[S01 dialogue CSV](../SOURCES.md#s01-dominica-dialogues) outside the checkout.
Run from the repository root with Python 3.11+ and the standard library.

~~~sh
python -I experiments/timing_risk.py /path/to/sperm-whale-dialogues.csv
~~~

The script checks the file hash and reuses the #88 selection. Expect 509
rows with prior, other and target CSV line numbers, indicators, forecast
probabilities, losses and the clarity check. Equal-date loss is 0.167958
at baseline, 0.168675 with the flag and 0.175879 after rotation.
No manual labeling is needed.

## T-199 Trio choice

Use a Python environment with NumPy, Pillow and pypdf (tested with
Python 3.14, NumPy 2.4.6, Pillow 13.0.0 and pypdf 6.19.0). Store the
[S23 CSV](../SOURCES.md#s23-norway-sonar-states) and
[S174G report](../SOURCES.md#s174g-gulf-trio) outside the repository.

```sh
curl -fLsS https://zenodo.org/records/5014421/files/spermwhale_sonar_state_series.csv -o ../norway.csv
curl -fLsS https://www.govinfo.gov/content/pkg/GOVPUB-I-655edc11032789b4b456bbb93b8fd9d6/pdf/GOVPUB-I-655edc11032789b4b456bbb93b8fd9d6.pdf -o ../swss.pdf
python experiments/trio_choice.py ../norway.csv ../swss.pdf --rows
```

The script checks the CSV and raw Im12 hashes. The same JPEG stream
from PDF page 128 can replace the PDF with a .jpg suffix. Use get_data()
on the Im12 XObject without re-encoding it. No manual mark selection.
Read the [plan](trio-choice-plan.md) and [result](../theories/failed/trio-choice.md).

Each row shows source and cue locator, nearer then farther tag and
starting locator, flag, projected and observed closure contrasts and
absolute error saved in metres. Locators are CSV lines including header
or plot minutes after midnight. Summary rows give label (or mark shift
in minutes and prior-motion filter), trials, marked count, mean absolute
errors for motion, update, unconditional update and rotation, then
marked wins and losses. Expect 368 trials in Norway and 378 in the Gulf,
with error rising by 0.162 and 0.857 m. The strict symbol repeat prints
its own Gulf rows.

Append `--audit` for the [rotation check](../theories/failed/trio-choice.md#why-did-actual-timing-beat-the-average-shift).
Cell rows show source, mixed and total groups, trials and marks in mixed
groups, and mean control error minus actual error. Expect 465027 and
201364 combinations at least as good as observed, then 168719 for the
strict Gulf repeat. The three differences in metres give source-only
minus observed, source-only minus grouped, and grouped minus observed.

## T-213 Next marked turn

Use a Python 3.11+ environment with xlrd 2.0.2. Place the 27 unchanged
[S04 launch sheets](#other-recordings) in an external directory D under
S04 with the original filenames. Save the [S19A CSV](../SOURCES.md#s19a-retagged-deployment)
as roles.csv directly under D. The script verifies the files.

```sh
curl -fsSL https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/roles.csv"
python -I experiments/next_turn.py "$D" --rows
```

See [plan](next-turn-plan.md) and [counts](../theories/failed/next-turn.md).
No manual labeling. Each hit gives date, recording, A and B rows (header
counts as one), roles, delay from A end in seconds, first intervening
role or next, first B since onset, bounded window, next from end and
first B from end. Summary lines give codas, anchor-role opportunities,
bounded codas and unique hit targets before any boundary filter, then
observed / mean shifted counts. Expect 107 / 74.705 overall, 44 / 32.430
adjacent by onset and 59 / 42.035 by end. The last lines show ranges
when omitting one date or recording.

## Vertical pace

[T-227 report](../theories/failed/vertical-pace.md) · [plan](vertical-pace-plan.md) ·
[post hoc checks](vertical-pace-checks.md) · [script](vertical_pace.py)

Use the [vertical gap](#vertical-gap) setup from the repository root.
Keep the same external directory with the [S01 CSV](#start-with-one-file),
all twelve [S06 files](#dive-forecasts) from Jacobs et al. v2 and the
[S19A table](../SOURCES.md#s19a-retagged-deployment) at
`Assayag/roles.csv`. Acquire the MAT files manually. No manual scoring.
[convergence.py](convergence.py) verifies checksums and selects links.
Tested with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

```sh
D="$HOME/whales2human-inputs"
"$D/gap-env/bin/python" -I experiments/vertical_pace.py "$D" --details
```

Expect 53 pairs, 15 fast. Equal-date absolute errors in metres are
0.28118601 (continue), 0.44194117 (damp) and 0.28250330 (cue).
Of 240 distinct rotations, 234 did at least as well. Details give
S01 A/B line numbers (header 1), fast and clean flags, changes u
and v, actual future depth and six forecasts in metres. Positive
changes mean deeper. Clean excludes other marked series during the
two seconds on either tag. The earlier control shifts the observation
and target windows together and keeps the original fast labels.

## T-236 Mid-buzz

Download [S101B Data Sheet 1](../SOURCES.md#s101b-buzz-tables)
outside the repository as sheet.zip. Python 3.11+ standard library.

```sh
python -I experiments/mid_buzz.py ../sheet.zip --rows
```

See [plan](mid-buzz-plan.md) and [results](../theories/failed/mid-buzz.md).
No manual decisions. Case lines give B and A buzz IDs, A endpoint,
B endpoint and B follow-up ltab IDs, lead in milliseconds, A rise,
B rise, prior slowing, past and future absolute depth changes and
error saved in metres. Date labels are deployment day, minimum lead
and A clock shift in milliseconds. Summaries give cases, unique donors,
A rises, prior slowdowns and MAE for repeat, B alone, B plus A,
unconditional extra reduction and rotated A. Expect 33, 8 and 15
primary trials with increased error on all three dates. The best
in-sample multiplier is 1, .935 and 1 respectively.

## One more mark

[T02 and endings](../theories/failed/next-click-mark.md) · [Plan](next-click-mark-plan.md) · [#242](https://github.com/DenisSergeevitch/whales2human/pull/242).

Use Python 3.11+ and an external directory D. Follow [Start with one file](#start-with-one-file) for S01/sperm-whale-dialogues.csv and [Other recordings](#other-recordings) for the 27 original S04/*.xls files. Use a directory containing just those 27 sheets for S04. The only additional file is the [S19A table](../SOURCES.md#s19a-retagged-deployment). From the repository root, with D set to an absolute path, run

```sh
mkdir -p "$D/S19A" "$D/mark-out"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S19A/retag.csv"
python3 -m venv "$D/mark-env"
P="$D/mark-env/bin/python"
O="$D/mark-out"
"$P" -m pip install xlrd==2.0.2
"$P" -I experiments/mark_tests.py
"$P" -I experiments/mark_prefix.py
"$P" -I experiments/next_click_mark.py "$D" --cases > "$O/main.tsv" 2> "$O/summary.txt"
"$P" -I experiments/mark_recount.py "$D" > "$O/recount.tsv" 2> "$O/recount.txt"
"$P" -I experiments/mark_verify.py "$O/main.tsv" "$O/recount.tsv"
"$P" -I experiments/next_click_mark.py "$D" --pairs > "$O/pairs.txt" 2> "$O/pairs-log.txt"
```

Both calculators check input fingerprints. Expect three synthetic tests and the prefix checks to pass. Expect 360 decisions with 185 continuations, probability differences below 1e-7, and 37/37 matching endpoints. In summary.txt the two changes and gains are phase then pace. On S01 expect 296 decisions with history Brier .052710, phase .053684 and pace .050554. The log includes sheet exclusions, counts of failed positions, all dated scores, reversals, refits and controls. In pairs.txt cue1 is phase and cue2 is pace.

Join the two headerless tables by excerpt and B row. Fields are excerpt, B row, k, A row, A click index, continued (1 if yes), phase sign, pace sign, then probabilities from position, history, phase and pace, then clean prefix (1 if yes). Rows include the header and click indices start at one. For an optional historical check, append the cases TSV from the [#231 replay](https://github.com/weals-theater/whales2human/blob/111a49ee840b5cb2b0aebac48421f835f0f44fe0/experiments/README.md#one-click-inside-a-completed-gap) as a third argument to mark_verify.py. The main replay has no dependency on that branch.

## T-246 Buzz endings

Download [S101B Data Sheet 1](../SOURCES.md#s101b-buzz-tables) as
sheet.zip outside the repository. Use Python 3.11+ standard library.

```sh
python -I experiments/buzz_ends.py ../sheet.zip --rows
```

[Plan](buzz-ends-plan.md) and [interpretation](../theories/current/buzz-ends.md).
No manual labelling. Times rounded to milliseconds. Each row gives
B and A mark IDs, B age in seconds, whether A was at least five
seconds old five seconds earlier, A ending flag, B ending outcome,
prior rate decline and depth band. Discordant lines give positive
and negative B/A pairs, age and positive-case outcome. Score columns
are matched positive and negative counts, weighted fractions ending
in each and their difference. Expect 7/14, 1/3 and 4/13 with
differences .17435897, 0 and .04210526. Drop lines count estimable
and total deletions then give extrema. Clock lines show tag, number
of estimable shifts, extrema and nearest negative settings in ms.

## Pitch motion

[Result and misses](../theories/failed/three-click-pitch.md) · [Plan and decisions](three-click-pitch-plan.md) · [Scorer](three_click_pitch.py)

From the repository root with Python 3.12, curl and unzip. The two tables are [SP1](../SOURCES.md#sp1-retagged-openings) and [S01](../SOURCES.md#s01-dominica-dialogues). Use the eight [S06 v2](../SOURCES.md#s06-depth-and-posture) files listed below. Download them individually from [Mendeley](https://data.mendeley.com/datasets/msvscjgtfp/2) or use the archive commands (3.03 GB before extraction). The script checks [SHA-256](inputs.sha256) before parsing. No hand editing needed.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S01" "$D/S06" "$D/retagged"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/retagged/dswp-2014-2016-retagged-maor-2025.csv"

# Skip the archive and loop if you already have the eight tag files.
curl -fLsS https://data.mendeley.com/public-api/zip/msvscjgtfp/download/2 -o "$D/jacobs.zip"
for tag in 14_106a 14_114b 14_119a 15_061b 15_078a 15_085a 15_090a 16_103a; do
    unzip -jn "$D/jacobs.zip" "*/sw${tag}prh10.mat" -d "$D/S06"
done

python3.12 -m venv "$D/pitch-env"
P="$D/pitch-env/bin/python"
"$P" -m pip install numpy==2.3.5 scipy==1.17.0
"$P" -I experiments/three_click_pitch.py "$D" --events
"$P" -I experiments/three_click_pitch.py "$D" --transfer --events
```

Expect **342 forecasts** with history MSE 0.12088648 and tempo MSE 0.12162882, then **26** with 0.13595929 and 0.13950681. Tested with Python 3.12.14. Omit `--events` for summaries. Each detail row gives the SP1 line (header = 1), issue tick in tenths of a second, tempo, attribution checks, observed motion, three predictions and both squared errors. A positive `partner_row` points to the second tag. S01 is unavailable for 103a. For 103a the S01 and second-tag flags default to zero because those checks are unavailable. `NA` in the pulse check indicates insufficient history or measurements.

### What gets scored

On one recorder per date, require non-focal, IDN zero, local role >1, two gaps of 20–600 ms and a span ≤1 s. Use only reported intervals for competing clicks, from 100 ms before onset through issue inclusive. Require 31 s of prior and 10 s of subsequent finite sensor coverage, respecting the [W02 release limits](dive.py) and dropping the last minute of each file. Take the earliest eligible decision, then wait at least ten seconds. These are counts of annotations excluded in sequence. The last two columns give date-specific mean squared errors.

| Date · tag | Starts | Role | Gaps | Competing | Coverage | Spacing | Scored | History | + tempo |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 · 106a | 105 | 50 | 2 | 28 | 15 | 5 | 5 | .127503 | .126077 |
| 2014-04-24 · 114b | 50 | 28 | 0 | 10 | 0 | 6 | 6 | .102132 | .105402 |
| 2014-04-29 · 119a | 95 | 59 | 0 | 6 | 0 | 17 | 13 | .059706 | .060402 |
| 2015-03-02 · 061b | 1,270 | 407 | 15 | 435 | 0 | 220 | 193 | .189309 | .189236 |
| 2015-03-19 · 078a | 182 | 70 | 2 | 54 | 0 | 31 | 25 | .125293 | .126297 |
| 2015-03-26 · 085a | 427 | 199 | 2 | 154 | 0 | 29 | 43 | .121980 | .122675 |
| 2015-03-31 · 090a | 333 | 142 | 0 | 92 | 0 | 42 | 57 | .120283 | .121312 |
| **Development** | **2,462** | **955** | **21** | **779** | **15** | **350** | **342** | **.120886** | **.121629** |
| 2016-04-12 · 103a | 134 | 47 | 11 | 27 | 0 | 23 | 26 | .135959 | .139507 |

There are 65 and 7 distinct SP1 recording labels. Labels can be truncated and several excerpts may belong to one encounter. Keep each date intact. Hold out 078a and 085a together (same wearer). Do not use the [six spent dates](#which-recordings-count). The separate 103a date has now been scored for this prediction.

### Measurement and checks

- Issue at tick `ceil(10 × TsTo) + 10`. For the next 100 pitch samples subtract a fitted straight line. With an unnormalized Fourier transform, sum the squared magnitudes at bins 2–4, double, take the square root and divide by 100. Score `ln(1 + RMS in degrees)`. The comparison windows end at issue and 100 ticks earlier. Movement at issue can include the first second since the sound began. The placebo ends its outcome strictly before click one.
- [History features and fit](three-click-pitch-plan.md#compare-the-same-forecasts) include pressure, recent motion and counts of marked starts. Add only `−log₂(first-to-third seconds)`. All scaling and fitting use training dates. No future movement, final coda length or pair label enters the forecasts. Source assignments are retrospective. Filtering in the supplied tag files may blur exact boundaries.
- Cyclic orders are drawn independently inside stretches with at most 120 s between successive decisions, including the unshifted order. Refit on rotated training cues. On transfer also enumerate the 864 rotations of the five test stretches alone. [The log](three-click-pitch-plan.md) preserves the failed and reversed controls, including the weaker-half score, and the original and revised S01 matches.
- [Attribution checks](../SOURCES.md#sp3-attribution-methods) do not select the primary sample. On simultaneous tags 266 four-gap matches fell at the three selected clock offsets versus two in the 60 displaced bins combined. Offset selection used these recordings. Of the 342 forecasts, seven had a unique, complementary and uncontested match with both five-click prefixes inside one second. A two-gap resemblance alone flagged 62 possible copies. A direct path and actual arrival at the animal remain unverified.
- Separately compare the median spacing of pulses **within** the first three clicks with earlier wearer calls. More than 0.10 ms difference flagged 230/322 and 16/22 checkable incoming calls, including all seven pairs. It also flagged 55/885 and 4/37 wearer calls, including 20/40 on 106a. Pulse spacing and role annotation may be related. See the [audit](three-click-pitch-plan.md#after-transfer-a-challenge-to-the-source-labels) for the abstentions and limits.

A separate calculation on these same files used integer nanoseconds, sine and cosine projections, and least squares with penalty rows in original units. It recovered all 368 decisions, the seven pairings, both rotation counts and the forecast errors to eight decimal places. This checks arithmetic on the same recordings.

## T-366 Local dialect and the next speaker

[Failed forecast and dates](../theories/failed/local-turn.md) ·
[Plan and revisions](local-turn-plan.md) ·
[Scorer](local_turn.py) · [Independent arithmetic audit](local_turn_audit.py)

From the root, set `D` to an external directory. Tested with Python
3.14.6. Use the two CSVs from [S01](../SOURCES.md#s01-dominica-dialogues),
the [S19A](../SOURCES.md#s19a-retagged-deployment) CSV and the eight
[S06 v2](../SOURCES.md#s06-depth-and-posture) tag files below.
The scorers check SHA-256 before use. Skip the ZIP step (about 3 GB)
if you already have the eight MAT files in `$D/S06`.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S01" "$D/S06"
C=https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data
for file in DominicaCodas.csv sperm-whale-dialogues.csv; do
    curl -fsSL --retry 2 "$C/$file" -o "$D/S01/$file"
done
F=dswp-2014-2016-retagged-maor-2025.csv
curl -fsSL --retry 2 "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$F" -o "$D/$F"
curl -fsSL --retry 2 https://data.mendeley.com/public-api/zip/msvscjgtfp/download/2 -o "$D/jacobs.zip"
for tag in 14_106a 14_114b 14_119b 15_061b 15_078a 15_085a 15_090b 16_103a; do
    unzip -jo "$D/jacobs.zip" "*/sw${tag}prh10.mat" -d "$D/S06"
done
python3 -m venv "$D/local-turn-env"
P="$D/local-turn-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
"$P" -I experiments/local_turn.py "$D" --details > "$D/dev-turns.txt"
"$P" -I experiments/local_turn_audit.py "$D" < "$D/dev-turns.txt"
"$P" -I experiments/local_turn.py "$D" --transfer --details > "$D/later-turns.txt"
"$P" -I experiments/local_turn_audit.py "$D" < "$D/later-turns.txt"
```

Omit `--details` and redirection for just the summaries. Expect 226/870
and 8/51 wearer starts, equal-date savings +.01150133 and −.00006001
bits. Each `turn` lists tag, cue and successor CSV rows (header is 1),
wearer outcome, seconds after click four, signed log-odds increment in
bits, history and updated probabilities, and saving. `excluded` gives
a reason for each rejected nonwearer anchor. No pretrained model or
new labels needed. The audit recalculates adjacency and the update
from the CSV, using the printed baseline. It also counts wearer starts
by sign and errors when picking the more likely role. Expect the worst
placement on 114b to save
.08184170 and the best on 090b to lose .01759580. For the original
recording boundaries pass `--as-released` to both development commands.

Optional manual provenance check, separate from scoring. In
[S28V](../SOURCES.md#s28v-caribbean-repertoires) filter `FULL` for REC starting
with `sw103a`. All 135 rows have SGUnit ZZZ, FVUnit EE and FVgrp 84.
See EE under the red branch in Figure 1, then compare Tables S2 and S3.
These labels do not independently identify either speaker.

## T-358 Caribbean dialect and depth

[Plan and decisions](clan-depth-plan.md) · [Results](../theories/failed/clan-depth.md)
· [Scorer](clan_depth.py). Run from the repository root with Python
3.11+ and curl. The example pins the versions used with Python 3.14.
Use a new directory outside the checkout.

```sh
D="$HOME/whales2human-inputs/t358"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 openpyxl==3.1.5
"$P" -I experiments/clan_depth_inputs.py "$D"
"$P" -I experiments/clan_depth.py "$D" --details > "$D/dates.txt"
"$P" -I experiments/clan_depth.py "$D" --transfer --details > "$D/transfer.txt"
"$P" -I experiments/clan_depth_check.py "$D" "$D/dates.txt" "$D/transfer.txt"
```

The [downloader](clan_depth_inputs.py) reuses the reviewed
[lead-runs reader](lead-runs/fetch.py) for public ZIP ranges and
SHA-256 checks. To supply files yourself use these exact paths.

- [S28V](../SOURCES.md#s28v-caribbean-repertoires) file 35056751 as
  `vachon.xlsx`. Use FULL. No spreadsheet recalculation.
- [S01](../SOURCES.md#s01-dominica-dialogues)
  `S01/sperm-whale-dialogues.csv` and the complete
  [S19A](../SOURCES.md#s19a-retagged-deployment) CSV as
  `S19A/sw103a.csv` (historical cache name).
- [S06](../SOURCES.md#s06-depth-and-posture) v2 in `S06/`.
  Use `sw14_106aprh10.mat`, `sw14_114bprh10.mat`, `sw14_119bprh10.mat`,
  `sw15_061bprh10.mat`, `sw15_078aprh10.mat`, `sw15_085aprh10.mat`,
  `sw15_090bprh10.mat` and for transfer `sw16_103aprh10.mat`.
  If the individual links fail use the [v2 ZIP](https://data.mendeley.com/public-api/zip/msvscjgtfp/download/2).

The scorer verifies [launch hashes](inputs.sha256) and three further
digests in `checked`. No manual annotation. The EE interpretation
requires reading [Figure 1](../SOURCES.md#s28v-caribbean-repertoires).
It is absent from the fitted forecasts. Each `case` line gives tag,
CSV row (header 1), recording, already slowing flag, isolated flag,
cue score, measured absolute depth change, repeat, history, augmented
forecast and absolute error saved (metres). `omit` lines identify
rejected prefixes. Adding `--original` to the two `clan_depth.py` commands
restores the analysis before screening prior starts for double credit.
Keep those outputs separate from the corrected run.

Expect `actual` lines with 434 forecasts over seven dates, 199 wins,
and mean absolute errors .7227443 / .6371415 / .6406820 m in order
of repeat, history and history with cue. On transfer expect 27 forecasts,
10 wins and .9487147 / .7063806 / .7416489 m. The last decimal may vary.
Run the [independent check](clan_depth_check.py) after the two corrected
runs have verified the inputs. It rebuilds cases and both forecasts from
those inputs without importing the scorer. Expect exclusions 2383, 2550,
2554 and `matched 461` with maximum discrepancy below 10⁻⁸.

## T-372 Trio activity

[Plan](trio-effort-plan.md) · [Results](../theories/failed/trio-effort.md)

Save [S23](../SOURCES.md#s23-norway-sonar-states) outside the checkout.
Run with Python 3.11+ standard library from the repository root.

```sh
curl -fLsS https://zenodo.org/api/records/5014421/files/spermwhale_sonar_state_series.csv/content -o ../spermwhale_sonar_state_series.csv
python -I experiments/trio_effort.py ../spermwhale_sonar_state_series.csv --details
```

SHA-256 checked. No manual coding. Expect all 97 45 96 44 53 51 45
51 9, rotation counts 84 and 91 of 110 and both 0. Summary columns
are marks, correct, matched, marked and control hits, earlier marked
and control hits, distinct controls, maximum reuse and paired ranks.
Each cue and control line lists roles in A, nearer, farther order,
A source key and five keys per recipient (last completed, previous,
target and two pre-cue bins latest first), outcome, earlier outcome
and two activity ratios. Clock rows give b and c offsets, matches
and advantages over chance and control.

A separate local reconstruction selected endpoints by binary search
in the complete records and compared decimal cross products. It
recovered all 96 matched keys and ranks and both differences at each
of 121 clock settings.

## T-384 Third gap

[Plan](third-gap-plan.md) · [Results](../theories/failed/third-gap.md)

Save the pinned [S19A table](../SOURCES.md#s19a-retagged-deployment)
as roles.csv one level above the checkout. Standard Python 3.11+,
from the repository root.

```sh
python -I experiments/third_gap.py ../roles.csv --details
```

SHA-256 checked. No manual labels. Expect 293 forecasts and 212
updates over seven dates with errors 26.572, 27.148, 27.140 and
164.223 ms for baseline, update, rotated and repeat. Trial rows
give tag, B and A CSV rows (header 1), A4 lead over B3 in ms or
a dash, update flag, target collision flag, target, base, updated
forecast and mean rotated absolute error. Date lines give trials,
updates, distinct updated A, wins, losses and four errors.
Ceiling rows give sample size, distinct availability sets, weight
candidates, best saving, weight, margin and best saving and weight
at the original 20 ms margin. Expect joint bounds .786623 and
.008048 ms with and without scoring B row 3311.

A separate local reconstruction used decimal timestamps, direct
mark comparisons and explicit peer rotations. It recovered the
293 assignments and forecasts. A second enumeration generated
breakpoints separately for each margin and reproduced both bounds.

## T-387 Third gap transfer

[Plan](gap-transfer-plan.md) · [Results](../theories/current/gap-transfer.md)

Save [S19A](../SOURCES.md#s19a-retagged-deployment) as roles.csv
and the 27 [S04 worksheets](#other-recordings) in S04 one level
above the checkout. From the root in a fresh Python 3.11+ environment
run

```sh
python -m pip install xlrd==2.0.2
python -I experiments/gap_transfer.py ../roles.csv ../S04 --details
```

The script checks S19A and [S04 hashes](inputs.sha256). No manual
classification. Expect 849 training prefixes, 12, 41 and 24 primary
forecasts, and 4, 35 and 22 updates. Score rows give tag, guard,
trials, updates, distinct A, singletons, wins, losses and four errors
(base, cue, historical and rotation). Case rows give recording,
B and A rows including header, usable A4 lead or dash, clear target
flag, target, base and four absolute errors in ms. Expect equal-date
64.403, 68.937, 64.030 and 68.501 ms. Bound lines give savings in ms,
then weight and guard for the worst-date and mean objectives.

A separate local pass used the earlier #384 prefix selector with a
separate May reader and enumerated training peers and local ratios
again. It recovered all 77 primary rows and their four errors.
A numerical search on each linear interval of each guard set checked
the exact ceilings. All 24 April assignments were recounted.

## Call endings

[T03](../theories/current/endings.md) asks whether a W01 ending hides a continuing train. [endings_followup.py](endings_followup.py) loads `closing.py` for its eligibility, duplicate removal and peer matching, then measures how soon the same local `Whale` label resumes in the same file. It follows the [plan](endings-followup-plan.md) committed before scoring.

```sh
python3 -I experiments/endings_followup.py --dominica "$D/S01/sperm-whale-dialogues.csv"
```

Expect 115 eligible, 74 forecasts, 71/74 within two and 54 matched. 67 forecasts have a documented follow-up, 65 of them within two. Resumption within 0.3 s gives **0/43 versus 0.00** expected, and within 0.5 s **2/43 versus 1.50**.

[endings_floor.py](endings_floor.py) follows the [floor plan](endings-floor-plan.md). It measures the interval from each call's end to the next start in the same file, by label and for any label. Expect S01 same label **0/3,429** in [0, 0.3 s) and S05 **524/5,628**. Any label gives 138/3,614 and 603/5,616; pairs with tied starts are skipped, 98 of them in S05. S05 `SegmentWhale` is reproduced by overlap order alone ([#159](https://github.com/DenisSergeevitch/whales2human/pull/159)), so its same-label count is not a same-caller figure. [label_order.py](label_order.py) replays that rule on both tables: expect S05 5,730/5,731 as released and 5,731/5,731 with gaps rounded to 1 ns, and S01 1,470/3,840. It also counts overlapping same-label pairs against 20 seeded within-file shuffles: S01 1/3,429 against a mean of 383.0 (351 to 405), S05 0/5,628 against 975.0.

```sh
python3 -I experiments/label_order.py --dominica "$D/S01/sperm-whale-dialogues.csv" --birth "$D/S05/Haifa_annotations.csv"
```

[endings_rescore.py](endings_rescore.py) follows the [rescore plan](endings-rescore-plan.md). It replays `closing.py --birth` as annotated, with suspect calls excluded and with each suspect call merged with its single next same-layer call. Expect 79/84, **71/76** and 71/84 within two, and matched 72/76 vs 42.17, **64/68 vs 32.33** and 64/76 vs 42.17.

## T-52 · Uneven spacing

[Plan](regularity-plan.md) · [Result](../theories/failed/regularity.md) · [Code](regularity.py)
· [Hindsight bound](regularity-bound.md) · [Focal audit](regularity-audit.md)

Use the [S01 download](#start-with-one-file) and the S06 files under
`$D/S06` from [Dive forecasts](#dive-forecasts). Of the 12 S06 files,
all except `sw15_078bprh10.mat` are used. For the optional role check,
save the raw [S19A Assayag CSV](../SOURCES.md#s19a-retagged-deployment) as
`$D/Assayag/roles.csv`. Omit the `--roles` option and path to skip only
that audit. All inputs are hash checked. We used Python 3.12.16.

```sh
python3 -m venv "$D/regularity-env"
"$D/regularity-env/bin/python" -m pip install numpy==2.3.5 scipy==1.17.0
"$D/regularity-env/bin/python" -I experiments/regularity.py "$D" --details --roles "$D/Assayag/roles.csv"
```

Expect **145 issued, 78 scored**, six scored dates. Equal-date mean
absolute errors in CV points are 4.505825 for repetition, 5.410871
for history and 5.460498 with A's CV. Shift tail 670/1,000, upper
bound on improvement by a monotone adjustment 0.210979. The role
check gives 74 complete triples. Expect 76 returns at the stricter
gap limit and 60 with alternate tags. `--details` prints each source
line's disposition for A and the prior, A and return lines, predictions
and errors for each scored case. No manual labels or external model.

## Recipient pitch

[T01 result and exclusions](../theories/failed/recipient-pitch.md) ·
[frozen plan](recipient-pitch-plan.md) · [follow-up checks](recipient-pitch-checks.md).
Use the [S01 CSV](#start-with-one-file) and all 12 S06 files from
[dive forecasts](#dive-forecasts) outside the checkout, preserving original
bytes. Download them manually from the linked archive. The script verifies
the launch checksums. Tested with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

```sh
D="$HOME/whales2human-inputs"
python3 -m venv "$D/pitch-env"
"$D/pitch-env/bin/python" -m pip install numpy==2.3.5 scipy==1.17.0
mkdir -p "$D/Assayag"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/Assayag/roles.csv"
"$D/pitch-env/bin/python" -I experiments/recipient_pitch.py "$D" --roles "$D/Assayag/roles.csv" --details
```

Omit the curl command and `--roles` argument to skip only the
[S19A label audit](../SOURCES.md#s19a-retagged-deployment). Omit `--details`
for just the counts and scores. Expect 42 primary events on four dates,
9/13 vs 16/29 lower endpoints, mean absolute errors 5.810903° (no change),
6.385559° (history) and 6.146825° (add tempo), 1,788/3,600 shifts at
least as favorable and 42 unique non-focal matches with the optional input.
Each detail block gives the S01 line including header, flags, true rotation,
both forecasts, absolute errors, whether tempo worsened error, and endpoint
pitches in degrees. The same events can appear in multiple diagnostics.

The earlier [listener depth test](#listener-depth) asks about a 3 m depth
increase 20 seconds after click five. Here the one-second deadline starts
at the first arrival. Measure signed pitch change over the next five seconds.
On 42 cases the 0.239° gain over history falls short of 0.25° and the
unchanged-pitch forecast still has lower error. For manual checks, the
trailing medians are −6.516° → −1.232° on S01 row 1304 and
−9.049° → −16.467° on row 2218.

Keep both orders of the interleaving screen. Applying six-second spacing
first and removing interleaved openings from the 42 leaves 20 cases
(4.774° → 4.812°). Removing them before spacing leaves 27 (7.610° → 7.796°).
Only 18 cases coincide. In the second order row 926 is excluded early,
so 928 qualifies and blocks 930 just 5.9118 seconds later.

## Overlapping endings

[T-50](../theories/current/offset.md) · [forecast plan](offset-plan.md) ·
[later control](offset-check.md) · [analysis](offset.py). Use the
[S01 dialogue file](#start-with-one-file) and [S06 pressure files](#dive-forecasts)
for sw14_106a, 114b, 119a and sw15_061b, 078a, 085a, 090a. Use the
[manifest](inputs.sha256) filenames ending in `prh10.mat`. The script
checks original bytes, assigns row numbers with the CSV header as 1 and
needs no hand labels. Tested with Python 3.12.16.

```sh
D="$HOME/whales2human-inputs"
python3 -m venv .venv
.venv/bin/python -m pip install numpy==2.3.5 scipy==1.17.0
.venv/bin/python -I experiments/offset.py "$D" --details
```

Expect **179 scored on seven dates**, 112 smaller errors, 67 larger.
Equal-date absolute error is 50.75089 vs 49.59160 ms, swap tail .162,
gain with prior movement −1.39309 ms. The post hoc B lookup alone gives
43.92343 ms. The details list every pair, A1 minus B1, B3 minus A2,
predicted and actual A durations, actual time left in B, both forecasts
and reduction in error (all ms). The last columns flag an endpoint
clear of other marks within 8 ms and name the B row paired for swaps.

An independent recount used decimal timestamps and enumerated all A
partners per B row in each REC. To check the regressions, append one row
per slope to the standardized design with a single √10 in its column, a
zero intercept entry and target zero. Solve ordinary least squares. This
recovered every pair and matched all displayed primary forecasts and
gains within 0.0000005 ms. Separate calculations also recovered the
motion scores and direct B lookup. Truncating each REC at B3 preserved
all 966 eligibility decisions and the selected prefix features. These
are computation checks on the same dates.

## Third role after two starts

[T-51](../theories/failed/thirdvoice.md) · [Plan](thirdvoice-plan.md) ·
[Sharma et al., S01](../SOURCES.md#s01-dominica-dialogues).
Use the original CSV and `D` from [Start with one file](#start-with-one-file).
Python 3.11+ standard library only. No manual assignments.

```sh
python3 -I experiments/thirdvoice.py "$D/S01/sperm-whale-dialogues.csv" --details
```

Expect 201 forecasts and 188 scores on five dates, with outside roles
in 29/56 close and 48/132 farther starts. Equal-date Brier rises from
0.164423 to 0.166424 after adding the cutoff. The script prints every
refit and shift, then a separate post hoc check without earlier outside
clicks crossing the pair (150 scores, gain +0.001415).

Omit `--details` for summaries. With it, `skip` gives the reason and
source lines, counting the header as line 1. Each `case` gives the
segment, three source lines, close and outside flags, prior appearance
of C's label, clearance in ms, two probabilities, two squared errors
and an earlier outside click flag. Recount by averaging each error
column within deployment, then averaging the five means.

## Three-minute returns

[T-53](../theories/failed/resurfacing.md) uses the original
[S01 dialogues](../SOURCES.md#s01-dominica-dialogues) and all twelve
[S06 v2](../SOURCES.md#s06-depth-and-posture) files in
[inputs.sha256](inputs.sha256). Follow [Dive forecasts](#dive-forecasts)
to place them outside the checkout. Also save the
[S19A CSV from Assayag et al.](../SOURCES.md#s19a-retagged-deployment) with its original
bytes as `$D/Assayag/roles.csv`. All fourteen hashes are checked. Tested
on Python 3.12.16 with NumPy 2.3.5 and SciPy 1.17.0.

```sh
D="$HOME/whales2human-inputs"
python3 -m venv "$D/return-env"
"$D/return-env/bin/python" -m pip install numpy==2.3.5 scipy==1.17.0
"$D/return-env/bin/python" -I experiments/resurfacing.py "$D" --details
```

Expect **51** decisions, 0/9 fast and 24/42 slower returns. Equal-date
Brier **.17324050** from history and **.18569036** with tempo, 636/999
rotations at least as favorable. The [script](resurfacing.py) prints the
[planned analysis](resurfacing-plan.md) and [additional checks](resurfacing-checks.md).
With `--details` each row gives the source line including header,
tag, tempo, interleaving, rise by clicks one and five, delay in seconds
(dash for no visit in time), probabilities and mistakes at ≥.5.

**Independent recount.** A separate implementation on the same files
recovered all 51 rows, flags and outcomes, both probabilities to eight
decimals and the rotation count. To repeat the check independently, sort
decimal arrival times per tag and count all marks within 2 ms of each
prefix click, truncating each search at the fifth arrival. Inspect the first four gaps only for the
Assayag join. Compute trailing medians by sliding five-sample windows,
split the indices at ≤10 m into consecutive runs and keep their starts
if length ≥50. Search the first such start strictly after each decision,
floored to 10 Hz. Fit a SciPy cKDTree on the other dates' scaled grid
histories. Query 30 neighbors, convert the smoothed counts to odds and
apply the multipliers. For the rotation check draw 999 offsets per bin
in date then time order and rotate the ordered labels right by each offset.
No manual annotation or new field observations enter this check.

## Timing within a coda

[T-84](../theories/failed/syntax.md) tests four [planned forecasts](syntax-plan.md). Use the pinned [S01](../SOURCES.md#s01-dominica-dialogues) `S01/DominicaCodas.csv` and the S02, S03 and S05 CSVs in [Other recordings](#other-recordings). Set `D` to the external input directory. The [analysis](syntax.py) and [independent calculation](syntax_check.py) require NumPy and SciPy.

```sh
export OPENBLAS_NUM_THREADS=1
details=$(mktemp)
python3 -I experiments/syntax.py "$D" --details > "$details"
python3 -I experiments/syntax_check.py "$D" "$details"
```

Expect 4,306 scored Pacific codas in Q15, with 60.30 ms error for the correction versus 56.61 ms for the opening beat. The checker should report a gain of −3.684110155 ms. Run the analysis without `--details` for summaries only.

## Shared sound in WhAM clips

[T-83](waveforms-report.md) checks all 1,501 [S07](../SOURCES.md#s07-wham-clips) WAVs. After following the [input instructions](waveforms-report.md#reproduction-and-credit), run from the checkout.

```sh
python3 -I experiments/waveforms.py "$D" --groups > "$D/groups.csv"
python3 -I experiments/waveforms_grid.py "$D" > "$D/grid.txt"
python3 -I experiments/waveforms_copy.py "$D" "$D/groups.csv" --details > "$D/copy.txt"
```

The [prefix lookup](waveforms-report.md#can-a-lookup-copy-the-next-100-ms) recovered 434/1,501 hidden continuations by filename. It could issue no predictions after grouping. The [follow-up plan](waveforms-copy-plan.md) fixes the split and controls.

The CSV assigns files to 1,029 groups including 708 singletons. Keep each group together when splitting data. These groups cannot establish the number of independent encounters. The second search should report 599 overlapping pairs touching 793 files. For all four tests and individual pulse choices use `python3 -I experiments/waveforms.py "$D" --details`.

## Previous openings

[T-92](../theories/failed/context.md) · @weals-theater with OpenAI Codex · [#92](https://github.com/DenisSergeevitch/whales2human/pull/92) · [Plan](context-plan.md)

Use the external directory `D` above. The [forecast](context.py) checks the
[pinned inputs](inputs.sha256) before reading them.

- [S01](../SOURCES.md#s01-dominica-dialogues) dialogue CSV and all 27 [S04](../SOURCES.md#s04-may-recordings) worksheets listed under [Other recordings](#other-recordings). The script screens sheets and duplicate views.
- [S06](../SOURCES.md#s06-depth-and-posture) `prh10.mat` files under `S06/` for 106a, 114b, 119a, 061b, 078a, 085a and 090a.
- [S19A](../SOURCES.md#s19a-retagged-deployment) retagged CSV at `$D/dswp-2014-2016-retagged-maor-2025.csv`, as in [Entry and movement](#entry-and-movement). Reuse that file or move the previously downloaded table to this path. Both scripts check the same SHA-256.

From the repository root in a Python 3.12 virtual environment, keep detailed
output outside the checkout. The [independent check](context_check.py)
rebuilds the primary forecasts from the source files.

```sh
python3 -m pip install numpy==2.3.5 scipy==1.17.0 xlrd==2.0.1
python3 -I experiments/context.py "$D" --details --transfer > "$D/context-details.txt"
python3 -I experiments/context_check.py "$D" --transfer --check "$D/context-details.txt"
```

Expect **206** issued forecasts with matching IDs, dates, targets and
probabilities within 0.000001. Of these, 142 development and 42 transfer
events had a scorable next mark. Adding order increased joint log loss by
0.03645 and 0.02349 bits per event respectively, weighting dates equally.
The checker reports these increases as negative gains.

A [post hoc check](context-role-diagnostic.md) drops one scored date at a
time. The small role gain changes sign on development. The original
joint prediction still fails.

## Two tags

@gulldan · 2026-12-21 · [#81](https://github.com/DenisSergeevitch/whales2human/pull/81)

The [T02 report](../theories/current/two-tag-order.md) uses two standard-library scripts. Get [S01](../SOURCES.md#s01-dominica-dialogues) as in [the first example](#start-with-one-file). Both scripts verify input hashes. Run from the repository root with Python 3.11 or newer. No manual labels or model fitting are needed.

```sh
D="$HOME/whales2human-inputs"
python3 -I experiments/two_tag_order.py "$D/S01/sperm-whale-dialogues.csv"
```

Expect **319** matched calls, **37** close pairs, **36** abstentions and one pair inside the gap. The [original plan](https://github.com/gulldan/whales2human/blob/2b76f43/theories/current/two-tag-order.md) required at least 20 inside or just after the gap. The script checks [the derived table](two-tag-starts.csv) row by row. `--write` regenerates it. Row numbers include the header. `s_a_ms` and `s_b_ms` measure Y minus X on each tag. `d_diff_ms` is the absolute difference of those lags. Only the row with blank `abstained` enters the planned score.

The first line is a synthetic check of the [lag correction](../theories/current/two-tag-order.md#correcting-the-chance-comparison). With a 2.2 ms contrast and 100 ms opening gaps, the source screen makes a just-after entry impossible. Even 20 inside entries on two simulated dates provide no support. For the observed pair expect `inside+reversed expected 0.2317` after screening, versus 0.06 unfiltered. The original and corrected inside-versus-after comparisons both give p = 1.

### Opening wait and voice check

Keep the first script's checked table. Get the additional [Assayag et al. file](../SOURCES.md#s19a-retagged-deployment) outside the checkout. These [follow-up checks](opening-wait-plan.md) reuse known recordings. Their pulse comparison uses the spacing of pulses **within** clicks. The forecast uses gaps **between** clicks and start times of calls.

```sh
mkdir -p "$D/S19A"
T="$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$T"
python3 -I experiments/opening_wait.py "$D/S01/sperm-whale-dialogues.csv" "$T" --trace
```

- **Voice check.** Expect 21 of 37 pairs above the contrast threshold on both tags with agreeing copies. Of 73 within-call controls, 14 also cross the threshold comparing one tag to the other. Rows 2720/2721 and 2790/2791 have margins −30.317 and −34.614 ms. Moving Y to its second mark gives +50.262 and +45.978 ms.
- **Forecast.** Expect 178 forecasts, 165 observed returns and 150 with rotation controls. On those 150, 15 improve and 13 worsen. Mean absolute errors in ms, averaging dates equally, are 2036.953 with Y alone, 1757.812 with both clocks, 1757.625 with the previous opening gap and 1758.180 after rotating gaps. The decision is inconclusive.
- **Trace.** Each `forecast` line gives S01 rows for X, Y's return, the previous X and the two previous Y starts in time order, then the actual wait, Y-only, shared and gap forecasts, mean rotated **error** (all in ms), and the post-scoring pulse check. `None` means no other issued forecast in that recording. `unscored` gives X and the reason. `pair` gives X on A/B and Y on A/B, the pulse decision and the two X-minus-Y contrasts. Omit `--trace` for summaries.

The separate transfer uses only sw103a on 12 April 2016 from S19A. Run the same command with `--transfer`. Row numbers in this mode refer to **S19A**, header included. Expect 2 issued, 1 observed, 0 changes. The observed wait of 109.5 ms gives 218.1 ms absolute error for both clocks together, the gap rule and the rotated control.

```sh
python3 -I experiments/opening_wait.py "$D/S01/sperm-whale-dialogues.csv" "$T" --transfer --trace
```

### First mark audit

[Question and results](../theories/current/two-tag-order.md#can-we-check-the-first-click-on-audio) · [Search and replay decisions](two-tag-audio-plan.md) · @gulldan · [#81](https://github.com/DenisSergeevitch/whales2human/pull/81)

Keep the S01 and S19A files above. For May alone, download the seven [S04 recordings and seven sheets](../SOURCES.md#s04-may-recordings) named in [sensor-shape.sha256](sensor-shape.sha256) into `$D/S04/`. Use the original FLAC and XLS files. Run in Bash from the repo root.

```bash
D="$HOME/whales2human-inputs"
P=(uv run --python 3.12 --with numpy==2.5.5 --with scipy==1.18.1 --with soundfile==0.14.0 --with xlrd==2.0.2 --with openpyxl==3.1.5 --with pyarrow==26.0.1 python -IB)
"${P[@]}" experiments/two_tag_audio.py "$D" --may-only
```

Expect 20 linked calls (22 at 2 ms), one close pair at both settings, zero retained. The `margins` are in ms. Strongest and earliest peaks give +592.883 and +593.600. The +30 ms control also passes 6/6. The `tail` lines give A/B worksheet rows including the header, the projected first-mark error and two peak ranks (1 beats all 20 shifts). Expect 10 and 13 links, one projected start on B at 142.674083 s and no new close pair. Offsets for that candidate are in samples at 60 kHz. No manual reassignment.

For the [workbook](../SOURCES.md#s81a-april-annotations) and [spectra](../SOURCES.md#s2b-click-spectra), use the original workbook download and the two OSF CSVs. Inspect the [S06 version 2 inventory](https://doi.org/10.17632/msvscjgtfp.2) for `sw15_091` to verify the day-091 filenames. No sensor download needed.

```bash
mkdir -p "$D/S04" "$D/S2B"
curl -fLsS 'https://drive.usercontent.google.com/download?id=1inSyh4nKBb7OMDxmoIfLDGprkYoWH37f&export=download&confirm=t' -o "$D/S04/Shane_Annotations.xlsx"
curl -fLsS https://osf.io/download/8jmp7/ -o "$D/S2B/codamd.csv"
curl -fLsS https://osf.io/download/eqvt5/ -o "$D/S2B/clickspec.csv"
"${P[@]}" experiments/april_marks.py "$D"
```

Expect four timing matches, Y on A at 1.725 ms, first-offset residuals −0.01175 and −0.02875 ms, and 0/47 and 2/50 other tails at least as close. Two opposite views lack spectra. The spectrum comparison uses only the same tag's five-click calls with complete focal spectra, log values centered per click over 1 kHz to below 10 kHz.

For the [WhAM search](../SOURCES.md#s07-wham-clips), use the two public Parquet parts below and a fresh `$D/S07/wav` path. If that directory already holds the 1,501 pinned numbered WAVs, skip the downloads and omit `--unpack`. The [existing unpacker](recipient/clips.py) verifies the part hashes before writing and the search checks the combined WAV hash. If packaging changes use the original WAVs at the linked revision.

```bash
mkdir -p "$D/S07/parts"
for i in 0 1
do
  curl -fLsS "https://huggingface.co/api/datasets/orrp/DSWP/parquet/default/train/$i.parquet" -o "$D/S07/parts/$i.parquet"
done
"${P[@]}" experiments/two_tag_audio.py "$D" --unpack
```

Expect 2,634 channels, both controls within 1 ms of 0.5 s, 21,981 and 22,088 possible broad placements (22,017 and 22,189 shifted) and zero tight placements. The same command repeats May. Both audio checks use the absolute output of a forward-backward third-order Butterworth bandpass from 2 to 18 kHz. The ±1 ms local maxima for WhAM must exceed six times the channel median. May uses the local median within ±50 ms. See [the plan](two-tag-audio-plan.md) for the distinct matching and control windows.

## Approaching the other opening

[T02 report](../theories/failed/approach-three.md) · [Frozen rules](approach-three-plan.md). Keep the inputs outside the clone. Get the [S01 CSV](#start-with-one-file) and exactly the 27 [S04 worksheets](#other-recordings) in their original formats. Save the [S19A table](../SOURCES.md#s19a-retagged-deployment) as indicated below. The programs verify the file versions. Source data and audio are not bundled. Python 3.11+ and xlrd 2.0.2 suffice. Run from the repository root, with D set to your external input directory.

```sh
mkdir -p "$D/S19A" "$D/out"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S19A/retag.csv"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install xlrd==2.0.2
"$P" -I experiments/approach_three.py "$D" --cases > "$D/out/primary.tsv" 2> "$D/out/summary.txt"
"$P" -I experiments/approach_three.py "$D" --skips > "$D/out/skips.tsv"
"$P" -I experiments/approach_independent.py "$D" > "$D/out/independent.tsv" 2> "$D/out/recount.txt"
"$P" -I experiments/check_approach.py "$D/out/primary.tsv" "$D/out/independent.tsv"
```

Expect 827 unique matches over 17 fields. Each tab-separated row has the excerpt name, original line numbers of current A, prior A, last B and next mark (header 1), outcome, history probability, both cue signs, both candidate probabilities, clean flag, two older-B signs, swapped shape sign and two rotation signs. Pairs are span then shape. NA identifies unavailable controls. The skip list has excerpt, line and reason for 2,197 exclusions within included excerpts. Ten omitted sheets are listed separately in the summary.

Development date means for history, span and shape are .237195, .240432 and .237179. The same scores for April 2016 are .246514, .231775 and .246434 and for May 2018 are .259609, .264267 and .263013. The 2016 case listing and excerpt deletions are post hoc. No manual choice determines a forecast.

## Return deadline

[T02, #381](../theories/failed/return-deadline.md) compares role forecasts
under the [fixed plan](return-deadline-plan.md). Run at the repository
root with Python 3.11+ and the standard library (tested with 3.14.6).
Use a fresh external directory. Check the source terms for
[S01](../SOURCES.md#s01-dominica-dialogues) and
[S19A](../SOURCES.md#s19a-retagged-deployment). Both programs require
the pinned SHA-256 of each file.

```sh
D=$(mktemp -d)
mkdir -p "$D/S01" "$D/S19A"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S19A/retag.csv"
python3 -IB experiments/return_deadline_tests.py
python3 -IB experiments/return_deadline.py "$D"
python3 -IB experiments/return_deadline.py "$D" --cases > "$D/primary.tsv"
python3 -IB experiments/return_deadline_check.py "$D" > "$D/independent.tsv"
wc -l "$D/primary.tsv"
cmp "$D/primary.tsv" "$D/independent.tsv"
```

Expect 24 synthetic boundary cases, a 37.682899% drop ratio and
1,430 rows with no difference. The independent program writes its
rational-arithmetic summaries to stderr. Tab-separated fields are
view, current A, prior A, prior B and immediate next line (header is
line one), B next, direction (+1 B first, −1 A first, 0 unchanged),
count and projected probabilities, E, W, P, Full and lag in nanoseconds.
WP is W and P. Keep the local decision tables outside the checkout.

## Return competition

[T02, #420](../theories/failed/return-competition.md) · [Plan](return-competition-plan.md).
From the repository root use Python 3.12 or 3.14, standard library.
Read the [S01](../SOURCES.md#s01-dominica-dialogues) and
[S19A](../SOURCES.md#s19a-retagged-deployment) terms. Both programs
check the pinned SHA-256 values. Keep inputs outside the repository.

```sh
D=$(mktemp -d)
mkdir -p "$D/S01" "$D/S19A"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S19A/retag.csv"
python3 -IB experiments/return_competition_tests.py
python3 -IB experiments/return_competition.py "$D" > "$D/main.tsv"
python3 -IB experiments/return_competition_check.py "$D" > "$D/check.tsv"
wc -l "$D/main.tsv"
cmp "$D/main.tsv" "$D/check.tsv"
```

Expect 11 timing boundaries per implementation, a tied-target check
and 1,428 identical lines. On stderr S01 has 115 short leads and
D +0.009451343, S +0.004829318 and reference +0.004034187. Verdict
`retire`. S19A contributes 44 separate rows. TSV fields in order
are tag, A line, prior A line, B line, next line (header is line 1),
next A/B/C, projection sign (+1 raises B), count probability, adjusted
probability, onset lag, lead from click two, pause from A's end, prior
B's end minus click two, group S/R/W and squared-error gain. Time
differences are integer nanoseconds. Negative gain marks a worse update.

## Next role agreement

[Second-click forecast](../theories/failed/return-at-two.md) · [forecast plan](return-at-two-plan.md) · [recorder comparison](../theories/failed/next-role-agreement.md) · [audit plan](next-role-agreement-plan.md) · [post hoc checks](next-role-agreement-checks.md). Python 3.11+ standard library, tested on Python 3.14.6. Use the original [S01](../SOURCES.md#s01-dominica-dialogues) and [S19A](../SOURCES.md#s19a-retagged-deployment) files. All four programs verify SHA-256 before scoring.

```sh
D="$(mktemp -d)"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01.csv"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S19A.csv"
python3 -I experiments/return_at_two.py "$D/S01.csv" "$D/S19A.csv" --cases
python3 -I experiments/return_at_two_check.py "$D/S01.csv" "$D/S19A.csv" --cases
python3 -I experiments/next_role_agreement.py "$D/S01.csv" "$D/S19A.csv" --cases --diagnostics
python3 -I experiments/next_role_recount.py "$D/S01.csv" "$D/S19A.csv" --diagnostics
```

The first two commands after downloading score the next role. Expect history → cue Brier .230754 → .231428 over 1,384 cases, and .262224 → .264149 on 44 more. Eighty forecasts can be scored on both recorders, with 74 agreeing B targets. The primary program prints each tag, current A, prior A, latest B and successor lines, outcome, cue sign, clean flag, rotated sign, count/history/cue probabilities and gain. The independent check prints the same locators, outcome and sign followed by the pace sign, clean flag, history and cue probabilities and gain. See the report for exclusions and date deletion.

The last two commands audit recorded series. Expect 225 initial links, 186 usable pairs, RR/RS/SR/SS = 122/2/4/58. Of 64 with any switch, 37 agree on both the switch and next train. The primary program prints date, A and B anchors, A and B successors, flags and first disagreement. The independent decimal recount prints A anchor, A successor, B anchor, B successor, flags and first disagreement. Its “ok” means “match”. CSV line numbers include the header. The two audit programs use the same data, with no manual assignments. The optional post hoc check finds six of 20 gap discrepancies consistent with changing one interior click.

## Fixed starts

[T-294](../theories/failed/fixed-starts.md) holds the timing of every
start fixed while varying coda lengths. Use Python 3.12.16 with
the standard library and the [S01](../SOURCES.md#s01-dominica-dialogues)
file from [Start with one file](#start-with-one-file).

```sh
python3 -I experiments/fixed_starts.py "$D/S01/sperm-whale-dialogues.csv" --check
python3 -I experiments/fixed_starts.py "$D/S01/sperm-whale-dialogues.csv" --details
```

Expect 290,922 legal permutations in the 148 small groups. Each
`anchor` line gives REC, original line including header, observed,
expected, minimum and maximum after counts. Summary columns give
view, anchors, variable after counts, after observed and expected,
then inside observed and expected. Of 2,491 anchors, 531 can change
their after count. The equal-date result is 9.049374 vs 9.365735
per 100 (lower tail .2268). See the [plan](fixed-starts-plan.md)
and [post hoc checks](fixed-starts-checks.md).
## Size and reply

[T-403](../theories/failed/size-reply.md) · [plan](size-reply-plan.md). Inputs: [S19A](../SOURCES.md#s19a-retagged-deployment) `dswp-2014-2016-retagged-maor-2025.csv` (SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`) and [S01](../SOURCES.md#s01-dominica-dialogues) `DominicaCodas.csv` ([checksum](inputs.sha256)), saved as `$D/S19A/` and `$D/S01/`. Both scripts verify the hashes. The scorer needs NumPy (tested with 2.2.2); the checker uses only the standard library.

```sh
python -I experiments/size_reply.py --self-test
python3 -I experiments/size_reply_check.py --self-test
python -I experiments/size_reply.py "$D"            # primary, 1000 shuffles, about 6 s
python -I experiments/size_reply.py "$D" --strict   # post hoc: float IPIs, tolerance 0
python -I experiments/size_reply.py "$D" --ipi float              # post hoc: first-scored float band
python -I experiments/size_reply.py "$D" --ipi decimal            # post hoc: unsnapped decimal strings
python -I experiments/size_reply.py "$D" --end-rule columns       # post hoc: only >40-gap codas unknown
python -I experiments/size_reply.py "$D" --coverage any           # post hoc: frozen rule, any later coda shows coverage
python -I experiments/size_reply.py "$D" --wearer-ipi all         # post hoc: first-scored rule, flagged wearer codas in the IPI
python3 -I experiments/size_reply_check.py "$D"     # independent check, same model
python3 -I experiments/size_reply_check.py "$D" --coverage-any    # checker, frozen coverage rule
python3 -I experiments/size_reply_check.py "$D" --wearer-ipi-all  # checker, flagged wearer codas in the IPI
```

Revised after review (post hoc, five fixes in both scripts; see [Revision](../theories/failed/size-reply.md#revision)). Codas with an incomplete gap vector have an unknown end. A wearer coda still running at the cue start counts as already calling. The 0.10 ms IPI band is compared exactly on each tag's 1/120 or 1/125 ms grid. A non-reply needs another annotated coda in the same tag and REC starting within 30 s after the 3 s horizon (fix 4). Duplicate-flagged wearer codas never enter the wearer IPI (fix 5).

Expected (primary, after fixes 4 and 5): fix 5 adds `excluded wearer IPI only flagged: 0`; development 75 candidates had a flagged wearer coda among the latest five (now duplicate in history 59, voice close to wearer 16; 0 retained), later 37 (29, 8; 0 retained); development voice close to wearer 126 and duplicate in history 61 (was 128 and 59), later unchanged (36, 31); every other number is the same as after fix 4. `--wearer-ipi all` (and the checker's `--wearer-ipi-all`) reproduces the fix-4 output. After fix 4: start-to-start gaps n 3700, median 3.54 s, 99th pct 13.15 s, 11 above 30 s. Development: 2 non-replies under the frozen rule are unknown (both smaller, sw061b rows 456 and 1176, 65.0 s and 760.0 s); later dates 0. 272 retained (267 known, 5 unknown); other exclusion counts as below. Larger 11/41 vs smaller 94/226; date-mean gain −0.002571357 (3/6 positive, coefficient negative in 5/6 folds); MH tag-stratified −0.146021951 (date bootstrap 95% −0.4772 to +0.0980), date-stratified −0.135934610; shuffle p = 0.8800; dominant date (179 cases) dropped −0.007997312, MH −0.276025237; bounds −0.003152390 (unknown = 1) and −0.001783854 (unknown = 0); `fails`. Later dates −0.008465980. Post hoc block: 149 distinct wearer codas, first cue per anchor 9/23 vs 68/126 (MH −0.106423213); run position −0.168960049; without sw078a +0.015. `--ipi float`/`decimal`: identical labels. `--strict`: 121 close voices (122 before fix 5), 277 retained, 12/45 vs 94/227, gain −0.002380469, MH −0.146020851, `fails`. `--end-rule columns`: 134 close voices (136 before fix 5), 280 known, 12/46 vs 99/234, gain −0.000445343, MH −0.159592911, `fails`. `--coverage any` reproduces the previous block exactly. The checker writes the same 2,510 case labels and the same scores to nine decimals.

Earlier version (after three review fixes, before fix 4): 457 duplicate-flagged rows (281 wearer rows). Development 1,876 candidates = 272 retained (269 known, 3 unknown) + 93 end unknown + 847 no recent wearer coda + 243 cue overlaps wearer coda + 232 wearer already calling + 1 no IPI + 128 voice close to wearer + 59 duplicate in history + 1 duplicate in target. Later 634 = 50 retained (44 known) + 584 excluded (157 no focal label, 5 end unknown). Larger 11/41 vs smaller 94/228 wearer starts within 3 s; date-mean Brier gain −0.002601282 (3/6 dates positive, coefficient negative in 5/6 folds); MH tag-stratified −0.144064533 (date bootstrap 95% −0.4772 to +0.1013), date-stratified −0.134018532; shuffle p = 0.8840; dominant date 2015-03-02 (181 cases) dropped and refit −0.007997312, MH −0.276025237; bounds −0.003385300 (unknown = 1) and −0.001783854 (unknown = 0); `VERDICT (development): fails`. Later dates −0.008456897. Post hoc (review) block: wearer 3/279 and non-wearer 538/892 consecutive pairs differ by > 0.10 ms; 150 distinct wearer codas, first cue per anchor 9/23 vs 68/127 (MH −0.103287185); MH by tag view and run position −0.166135314; leaving out sw078a +0.018. `--ipi float` and `--ipi decimal`: identical labels (float gain −0.002601282, dominant −0.007997327). `--strict`: 122 close voices, 277 retained, larger 12/45 vs smaller 94/229, gain −0.002411559 (coefficients negative in 6/6 folds), MH −0.143854613, verdict `fails`. `--end-rule columns`: 20 end unknown, 285 retained, 12/46 vs 99/236, gain −0.000486640, MH −0.157626872, `fails`. Both self-tests pass. The checker writes the same 2,510 case labels (`--cases`) and the same scores to nine decimals.

Earlier version (first scored, before the review fixes): 457 duplicate-flagged rows (281 wearer rows). Development 1,876 candidates = 307 retained (304 known, 3 unknown) + 863 no recent wearer coda + 267 cue overlaps wearer coda + 220 wearer already calling + 1 no IPI + 152 voice close to wearer + 65 duplicate in history + 1 duplicate in target. Later 634 = 54 retained + 580 excluded (157 no focal label). Larger 13/52 vs smaller 106/252 wearer starts within 3 s; date-mean Brier gain −0.000030194 (5/6 dates positive, coefficient negative in 6/6 folds); MH tag-stratified −0.185140559 (date bootstrap 95% −0.4772 to −0.0231), date-stratified −0.166518081; shuffle p = 0.8290; dominant date 2015-03-02 dropped and refit −0.007411251; bounds −0.001532163 (unknown = 1) and +0.000670506 (unknown = 0); `VERDICT (development): fails`. Later dates −0.016638585. `--strict`: 146 close voices, 312 retained, larger 14/56 vs smaller 106/253, gain +0.000061175 with coefficients negative in 6/6 folds, MH −0.181772739, verdict `fails`. The checker writes the same 2,510 case labels (`--cases`) and the same scores to nine decimals.
## Pair distance

[T-297](../theories/current/pair-range.md) uses the
[S01](../SOURCES.md#s01-dominica-dialogues) dialogue CSV and `DominicaCodas.csv`,
the [S19A](../SOURCES.md#s19a-retagged-deployment) retagged table for date
lookup and, optionally, eight [S06](../SOURCES.md#s06-depth-and-posture) v2
depth files (078a, 078c, 090a, 090b, 091a, 091b, 119a, 119b). Every input is
checked against [pair-range.sha256](pair-range.sha256), with paths relative
to `$D`. The acoustic part needs only Python 3.11+ and the standard library.
The depth rival needs SciPy. We used NumPy 2.2.2 and SciPy 1.15.2.

~~~sh
python3 -I experiments/pair_range.py --selftest
python3 -I experiments/pair_range.py "$D"
"$D/listener-env/bin/python" -I experiments/pair_range.py "$D" --depth
python3 -I experiments/pair_range.py "$D" --speed 1536
~~~

Expect 368 candidate links on five tag pairs: 152 directed, 51 with role 1 on
both tags, 111 with role 1 on neither, 21 with a competing click and 33
outside the ±1.5 s window. They form 18 bouts, 12 qualifying and 6 excluded.
The score is closing 0, opening 3 and stable 9. With 1536 m/s it is 0, 4 and
8. The frozen verdict is inconclusive with fewer than six non-stable bouts.
These classes assume the caller credits are right. If one source made the
codas, a real range change is fitted as clock drift and scored stable, so
the 0 closing does not exclude closing. `--selftest` now also checks this
case (post hoc): one caller, alternating credits, a true 6 m approach over
120 s and zero drift give a stable bout with −33.3 ppm of fitted drift. The
selftest output is unchanged (`selftest passed`), and so is the bout output
apart from the two-way label (earlier version: `two-way (drift-free) bouts`).
The two-way bouts give q = 0.37, 1.89 and 2.74 m. The exploratory day fits give
q = +0.11 m on 090a–090b (linear clock, 7.94 h) and third-voice residuals
of −4.1 to +4.2 ms. Each bout line lists its first and last S01 row (the
header is row 1), its links in each direction, change, standard error and
depth separations. No manual steps.

## T03 · Only three of 15 matched closing gaps separate the next-voice waits

[Plan](closing-entry-plan.md) · [Method](closing_entry.py) · [Results](../theories/current/closing-entry.md) · @AlexVolkov31 · [#501](https://github.com/DenisSergeevitch/whales2human/pull/501)

Python 3.12 standard library. Use the [S01 and S02 versions](inputs.sha256) and the exact [S19A CSV](../SOURCES.md#s19a-retagged-deployment). The script checks all hashes. Set `D` to the input root. No manual scoring.

```sh
python3 -I experiments/closing_entry.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" "$D/S02/pacific_coda_data.csv"
```

15 pairs on four dates. Wait fell by 0.143 s with equal dates, p = .25. Twelve pairs hit both caps. PALI advance 16/48 vs 38/48. Inconclusive. Seek blind boundaries with continuous coverage and separate callers.
