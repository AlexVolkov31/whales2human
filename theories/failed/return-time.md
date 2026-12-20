# T02 · Does a longer opening gap predict a later return?

**The added gap missed the prediction target.** Across 83 returns on six
dates, mean absolute error increased from **1,207.5 to 1,219.8 ms** when
each date counted equally. Five small or moderate wins were outweighed by
one large loss. This retires one timing rule. It leaves the broader
[shared rhythm question](../current/shared-rhythm.md) open.

## What was predicted

Using [Sharma et al.'s Dominica dialogues](../../SOURCES.md#s01-dominica-dialogues),
start a clock 400 ms after a non-wearer call begins. Given that the tag
wearer's next marked call starts in the next eight seconds, how much
longer will we wait? Keeping the clock fixed means a long gap does not
automatically shorten the target by delaying the forecast.

The [plan](../../experiments/return-time-plan.md) compared the wearer's
recent timing and local call counts with the same inputs plus the first
gap of the incoming call. Each date was held out in turn, including all
its clips. The cue was expected to lengthen the forecast. This is an
exploratory reanalysis of development recordings, including examples
studied in [W03](../../discoveries/paired-starts.md). The six spent dates
were excluded. [PR #10](https://github.com/DenisSergeevitch/whales2human/pull/10)
uses an overlapping clock and sample, counting clicks to predict entry
within one second. Here both the interval and the wait are continuous.

| Held-out date | Returns | History error (ms) | With gap (ms) | Improvement (ms) |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | 5 | 693.49 | 563.97 | +129.53 |
| 2014-04-24 | 0 | — | — | — |
| 2014-04-29 | 3 | 1340.80 | 1232.47 | +108.32 |
| 2015-03-02 | 57 | 1474.97 | 1471.11 | +3.86 |
| 2015-03-19 | 5 | 1481.94 | 1474.94 | +7.00 |
| 2015-03-26 | 11 | 959.94 | 1316.20 | −356.26 |
| 2015-03-31 | 2 | 1293.83 | 1260.02 | +33.81 |

Averages and differences use unrounded errors. The planned gain was at
least 50 ms. The observed gain was **−12.290 ms**. Slopes were positive
in all six folds (median 1.715 seconds per second). Five wins in six
give a one-sided sign reference of 7/64 = 0.1094, above 0.05. With
overlapping training sets and few dates, the sign calculation is
descriptive. The 83 returns are correlated.

- **Dominant date.** Removing 2 March and refitting left 26 returns.
  Error rose from 1,201.0 to 1,275.7 ms with the gap. Only two dates
  improved and the median slope dropped to −0.006.
- **Wrong cue.** For 77 returns in clips with multiple opportunities,
  rotating first gaps against fixed returns raised the augmented error
  from 1,140.7 to 1,151.8 ms (mean over five dates). The correct pairing
  beat this control slightly, while failing against history on the full
  sample. Rotation preserves cue order around a circle but can disturb
  local changes in activity.
- **Boundary check.** Rows 122/123 left just 0.4 ms after the clock.
  In a [post hoc sensitivity](../../experiments/return-time-check.md)
  dropping waits up to 50 ms removed four cases. For the remaining 79,
  error was 1,228.4 versus 1,242.0 ms. The primary score stands.

## What a miss looks like

On 26 March, after wearer rows 1758 and 1759, row 1760 opened with a
37.63 ms gap. Row 1761 began 1,408.7 ms after the clock. History predicted
1,410.0 ms. Adding the gap predicted only 127.9 ms. In the other direction,
rows 1909/1911/1912/1913 gave a wait of 216.7 ms. The cue cut the error by
510.1 ms but still predicted the start 1,635.1 ms late. Row numbers count
the header as one. [Replay all signed errors](../../experiments/README.md#wearer-return-time).

## Who qualified

Of 3,030 development calls, the preselected seven tags supplied 2,491
calls (13,973 clicks, 103 REC clips). The other 539 rows were used only
to check possible duplicate credits. The project convention assigns
role 1 to the tag wearer. Other roles can pool animals. We used the
published separation without choosing pairs for their synchrony. We
flagged 45 wearer rows with a possible cross-tag wearer match. Repeated
patterns can match by chance.

Of 966 wearer starts, sequential exclusions were 3 tied starts, 409 with
no intervening other role before the next start or clip end, 84 lacking
recent history, 5 with ambiguous history, 223 with missing first gap or
overlap, 47 already returning at freeze, 87 without a usable incoming
gap at freeze, and 1 crowded cue. Of the 107 left, 4 had no later wearer
mark in the clip, 16 came back outside the horizon and 4 had a disputed
or crowded return. This left 83 distinct target rows in 23 clips.

The 10 ms collision screen and cross-tag comparisons are offline checks.
They cannot resolve echoes, missed calls, sound paths or whether a
particular animal heard a cue. Arrival times share one recorder per
comparison. The forecast depends on published segmentation and positive
follow-up. No silent interval, call probability, intention or causal
response can be inferred. Movement and posture are absent from this
acoustic baseline. The next test needs new, independently attributed
encounters with synchronized movement and verified recording coverage.
