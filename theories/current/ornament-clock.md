# T-134 · Does the extra click set the next start time?

**The five-pair result did not get an adequate replication.** After
removing the entire discovery date, only one pair met the same rule
on twelve other S01 days. Among three marked repeats with a prompt
change of voice, the clock using the actual extra click had greater
mean error than a simple forecast from the preceding click. We cannot
decide whether a whale had already prepared to enter.

## What changes outside 2 March 2015?

[The original five pairs](https://github.com/DenisSergeevitch/whales2human/pull/125)
came from one day and gave 5/5 vs 2/5 next starts by a different role
within two seconds. The [frozen follow-up](../../experiments/ornament-clock-plan.md)
keeps the comparison and tests a timing alternative. Each side uses
the same wait beyond the repeated base. A two-second hit requires the
very next marked start to belong to another role. Both sides require a
mark within eight seconds, so absence of sound is never inferred.

The [S01 data](../../SOURCES.md#s01-dominica-dialogues) are the same
as in [#115](https://github.com/DenisSergeevitch/whales2human/pull/115).
Use the authors' flags and one tag per deployment day. The six other
development days are reused. The six later ones were used by previous
studies. No claims of untouched dates. Use tag IDs to avoid inferring
the calendar year from day-of-year codes alone.

| Sample | Rows | Candidate extras before timing gates | Pairs | Two-second hits, extra / plain | Four-second hits |
| --- | ---: | ---: | ---: | ---: | ---: |
| Other S01 development | 1,207 | 6 | 0 | — | — |
| Later S01 | 592 | 3 | 1 | 1 / 0 | 1 / 1 |
| May 2018 proxy | 399 | 7 | 1 | 1 / 0 | 1 / 0 |
| July 2023 proxy | 5,731 | 29 | 6 | 0 / 0 | 0 / 0 |

S01 tag 115b rows 3394–3396 gave a different role 773.4 ms after
the extra mark. The matched comparison, rows 3357–3359, gave one
2,043.7 ms after its virtual mark. Just 43.7 ms separated this control
from the cutoff. Removing this date leaves no S01 pairs.

[May 2018](../../SOURCES.md#s04-may-recordings) and
[July 2023](../../SOURCES.md#s05-birth-encounter) are separate tests
of an additional mark following a matching prefix. Neither archive
has equivalent expert ornament flags. Keep all 17 birth segments
together. The May match came from May 20. There were no pairs on
May 23. All seven structural pairs were row-disjoint. Dropping May 20
leaves zero gain, dropping July leaves a single win. Both S01 and
the proxies had only one two-second discordance (two-sided paired
sign reference 1). Neither met the ten-pair, three-day, four-discordance
rule. No pooling with discovery or across label definitions.

## Could the second voice already be entering?

Before excluding early entries, take a different next role starting
over 10 ms and at most two seconds after the last base click. Compare
the same onsets using two fixed training medians from the original
five cases. Predict 297.4121 ms after the base versus 124.1500 ms
after the additional click. With two earlier starts by the entering
role within 30 seconds before the cue, also continue its previous
interval once. That comparison uses the eventual role retrospectively.

| Sample | Tagged clock cases | Mean absolute error from base / extra (ms) | Common prior-period cases | Prior period / extra error (ms) |
| --- | ---: | ---: | ---: | ---: |
| Development | 1 | 108 / 107 | 0 | — |
| Later | 2 | 374 / 464 | 2 | 9,197 / 464 |
| Proxies | 4 | 176 / 177 | 3 | 1,048 / 224 |

Across the three S01 cases, the two fixed clocks missed by **285 vs
345 ms**. The extra clock helped by 1.2 ms on 078a and lost 87.3 and
93.0 ms on 100b and 115b. All three starts followed the extra click.
The prior-period forecast was poor where available but had only two
S01 cases. Failure to repeat a period does not prove a reaction.

Proxy equal-day savings averaged +17 ms and ranged from −29 to +53 ms
after date deletion. One July case began **26.5 ms before** the final
mark on the recorder. Excluding it leaves three proxy cases at 186 vs
186 ms. Rotation tied the extra clock on pooled error in every group.
Most dates supplied a single clock case, making the shift uninformative.
No timing comparison reached ten eligible events.

## A different question after the main result

The [scope check](../../experiments/ornament-clock-check.md) removed
the repetition requirement on the same S01 dates. Of 37 screened marked
series, seven had a prompt change of role under the prefix clock.
This includes the three cases above. In six the new role started later.

In **sw134a, rows 3801/3802**, the other start reached the tag 52.036 ms
after the penultimate click and **139.740 ms before** the labelled last
click. This was not a qualifying matched repeat. Assuming correct role
and click assignment and direct arrivals, that onset cannot have been
triggered by hearing that last click. It does not establish an intention
to enter, or rule out responses to earlier cues. The timing error was
327 vs 360 ms across the seven cases. The equal-day saving was −29 ms
and remained negative on every deletion (−40 to −18 ms).

## Checks and limits

The first run stopped on a mistyped S05 checksum. The corrected
manifest hash passed. A second run stopped on uninitialized reporting
lists on the first date. The fixes changed no rule. The primary log
was byte-identical after adding the scope check. Another implementation
using decimal timestamps, a backward scan and an independent label
reader recovered every pair and every clock score.

Role labels, path lengths, missed marks, annotation conventions and
shared activity limit all conclusions. A timing gain alone would not
show a handover. Seek more independent encounters with synchronized
source positions, ongoing rhythms and blinded ornament boundaries.

[Counts](../../experiments/ornament-clock-counts.csv) ·
[Replay](../../experiments/README.md#ornament-timing-on-other-days) ·
[Related question](shared-rhythm.md)
