# T-99 · By click four, does the spacing inside the opening help?

**On other dates, the pattern of the first three gaps beat their
combined duration for predicting the marked ending and the next
gap together.** The simpler explanation that only the last gap and
overall pace matter remained competitive in Dominica. This is a
forecast of recorded structure. It provides no translation or
evidence about what a listener understands.

## A test that never reads the finished type

[W04](../../discoveries/fourth-click.md) predicts reaching seven clicks.
[#67](https://github.com/DenisSergeevitch/whales2human/pull/67)
found little cross-clan coverage under that gate.
[#86](https://github.com/DenisSergeevitch/whales2human/pull/86)
raised the issue of repertoire. A label assigned to the completed
series may already constrain its length. Here the task, outcome and
comparison differ from W04 and the tempo correction in
[#84](https://github.com/DenisSergeevitch/whales2human/pull/84).

At the fourth click, record the first three gaps. In the same archive,
within Pacific clan and within the same W04 gate class, find eleven
neighbors on **other dates in Dominica or other years in the Pacific**.
One method compares the three gaps separately by squared log distance.
The other uses their total duration, keeping the same coarse W04
information. Both exclude identical prefixes. A third comparison
rotates training outcomes by one row within that test's training
pool, holding neighbors fixed. No test outcomes enter selection.

Use the most common click count among neighbors, preferring the
smaller count on ties. For predictions beyond four clicks take the
median next gap among those voting for that count. A hit needs both
the exact count and a next gap within a factor of 1.15. Predicting
a stop correctly at four also scores. Use the [frozen plan](../../experiments/early-template-plan.md)
and its [source note](../../experiments/early-template-source-note.md).
The printed locator includes the header as row one.

## What worked

| Sample | Scored | Three gaps | Span | Rotated | Equal-group gain over span |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dominica, 7 dates | 2,450 | 1,729 | 1,482 | 1,446 | +9.72 pp |
| Pacific, 21 scorable years | 19,482 | 8,005 | 6,810 | 6,256 | +5.31 pp |

The raw rates are 70.6% vs 60.5% and 41.1% vs 35.0%. The last
column weights each date or year equally. Gains beat the five-point
criterion, were positive on all seven dates and on 18 of 21 Pacific
years (two losses, one tie), and survived removing each single group.
The deletion ranges were +8.54 to +11.09 and +4.84 to +5.80 points.
Dropping the largest group in each archive (2 March 2015 and 2000)
gave +8.89 and +5.17 points. The planned deletion rule required a
positive gain, not five points after deletion. Equal-group advantages
over rotation were +11.47 and +9.44 points. This control disrupts
the link imperfectly when similar calls occur together.

| Diagnostic | Dominica, shape vs span | Pacific, shape vs span |
| --- | ---: | ---: |
| Count only | 2,090 vs 1,854 | 9,295 vs 8,077 |
| Joint, actual continuation | 1,510 vs 1,472 of 2,199 | 5,723 vs 4,707 of 16,177 |
| Correct stops at four | 219 vs 10 of 251 | 2,282 vs 2,103 of 3,305 |
| Shape alone won / span alone won | 337 / 90 | 2,656 / 1,461 |

In Dominica **209 of the 247 extra hits came from four-click stops**.
In the Pacific 1,016 of 1,195 came from continuing calls. Both
archives met the original criterion but for different mixes of hits.
The continuing subset is defined using outcomes and cannot be used
for selection at click four. For counterexamples, S01 row 12 has
the correct count in both methods but only the span vote gets the
next gap right. S02 row 23 has eight clicks. The pattern vote says
seven, the span vote gets both targets right. S01 row 4 and S02 row
20 show the reverse win.

## Trying to remove the effect

After viewing those scores, we [froze a stronger challenge](../../experiments/early-template-challenge.md).
Exclude all training prefixes within 2 ms on each gap. Give a third
model the mean of the first two gaps twice and the last gap once.
This preserves pace and the most recent interval while discarding
how the first two gaps split. No completed-series types are used.

| Archive | Scored | Full | Span | Compressed | Full minus compressed, equal groups | Deletion range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Dominica | 2,450 | 1,729 | 1,484 | 1,734 | +0.32 pp | −0.34 to +0.60 |
| Pacific | 19,482 | 8,015 | 6,785 | 7,215 | +1.51 pp | +0.87 to +1.97 |

Among continuing calls the equal-group advantage over compression
was +0.43 points in Dominica (deletion −0.22 to +0.73) and +1.96
in the Pacific (+1.34 to +2.56). **The stronger cross-archive test
failed.** The pooled Dominica comparison even favors compression by
five hits. Both archives still favor full spacing over span after
the near-copy exclusion. Neither contrast establishes discrete units.

## Coverage and limits

From 3,840 [S01](../../SOURCES.md#s01-dominica-dialogues) entries
we omitted 1,349 on other tags or dates, including the six spent
dates, and 41 short openings. Use one development tag per date.
From 24,237 [S02](../../SOURCES.md#s02-pacific-codas) entries,
exclude 682 unassigned, 3,975 short, row 19264 with conflicting
date and year, and 97 with too few training peers. The original
reader stopped at that conflict before Pacific scoring. The rerun
preserved S01 results. Gap-derived counts matched archived counts
for all scored rows. In S02 **19,476 of 19,482** cases fall outside
the original W04 gate. Six are mild, none sharp. This cannot resolve
W04 in the Pacific.

See [group totals](../../experiments/early-template-groups.csv) and
[replay](../../experiments/README.md#patterns-at-click-four). An
independent fold-by-fold implementation using decimal gap parsing,
partial selection and separate voting reproduced every locator,
forecast and score in both runs. This checks computation on reused
data. Dates and years may share whales, equipment or annotation
conventions. Some training dates postdate the test. The task is
cross-validation, not a prospective trial. An independent blinded
audio recount on new encounters could separate stereotyped endings
from boundary conventions. This does not change the launch findings.
