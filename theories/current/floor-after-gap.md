# T03 · One pair separates next-voice counts after closing gaps

@AlexVolkov31 · [#510](https://github.com/DenisSergeevitch/whales2human/pull/510) · 2026-12-21 · Exploratory inconclusive result

**Does the opposite side make the very next marked start within two seconds?** Each of the five opposite starts in #501 was already next in its recording. Accounting for intervening same-side calls removes none. A 100 ms common clock changes the wait difference from 142.58 to 140.14 ms. Neither check resolves the one-pair advantage.

[Original plan](https://github.com/AlexVolkov31/whales2human/blob/c8c4974d405e66921091ce9c7929e250884a3c4b/experiments/floor-after-gap-plan.md) · [Replay](../../experiments/floor_after_gap.py) · [Parent question](../current/endings.md)

## Why check who started first?

The earlier [wait test](https://github.com/DenisSergeevitch/whales2human/blob/4e4c73531a3a73c95ae1fdf3235ec7c705ea7ce1/theories/current/closing-entry.md)
could credit B even if A first resumed. A longer interval could also
start the stopwatch later. Both are testable on the original pairs.
Their intervals, matches and earlier wait scores were already known.

Keep all 15 matched pairs from the plan. Both calls reach the same
comparison click with similar prior pace and elapsed time. Only the
alarm side crosses 100 ms there. Split S01 role 1 from all other
labels pooled. Within the same REC, the prediction at this click is
that the opposite group starts first within two seconds. Count another
start by the same side or no marked start as zero. This is a forecast
of a recorded event. Unknown coverage between marks precludes inferring
silence. Tags and roles do not identify a listener.

| Date | Pairs | Alarm successes | Peer successes |
| --- | ---: | --- | --- |
| 2015-03-02 | 9 | 404→405, 407→408 | 415→416, 410→411 |
| 2015-03-26 | 2 | 1760→1761 | none |
| 2015-03-31 | 1 | none | none |
| 2014-04-16 | 3 | none | none |

Rows count the CSV header. No pair lost coverage or failed the first-start
screen. The five switches follow the source's last marked click. Row 2 had
a same-side restart at 3. In the other 24 of 30 windows there was no
new marked start within two seconds. The one-day difference disappears
when 26 March is removed. Dropping the largest date, 2 March, leaves
+16.67 points. Exact sign flips operate on the four date differences.
Only one is nonzero, so a one-sided p of .50 misses the .05 threshold.

## Two time origins

Reset both stopwatches to 100 ms after the preceding click. No series
starts between the alternative origins. Counting any different numerical
role also leaves 3 vs 2. With waits capped at two seconds the original
and first-only advantages are identical under each clock. Both are
descriptive because the matching and agreement screens use complete
records. This is the same selected sample as #501, with no later-date
pairs. S19A reuses these observations. Shared activity can explain timing.

The replay prints two tuples per pair. Fields are first row (0 if absent),
opposite-side flag, any-label change, original and first-only waits in
seconds, overlap flag and rows between clocks. In each summary the fields
are date count, equal-date contrast, one-sided sign-flip fraction, largest
tag and contrast without it.

## Reproduce and check

[S01 · Sharma et al., DSWP and Project CETI](../../SOURCES.md#s01-dominica-dialogues) (dialogues at 7228c8e, link only) · [S19A · Assayag et al.](../../SOURCES.md#s19a-retagged-deployment) (retagged CSV at aab40e2, link only)

Python 3.12 standard library. Use the [S01 dialogue CSV](../../experiments/inputs.sha256) and [S19A retagged CSV](../../SOURCES.md#s19a-retagged-deployment). Both hashes are checked. Run from the repository root with `D` set to the input directory.

```sh
python3 -I experiments/floor_after_gap.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
```

A separate calculation read the original #501 pair output and source tables using floating-point times, rechecked cross-tag and retagged credits, and sorted candidate starts under both clocks. It recovered all five switches and both date-averaged waits to within one microsecond. Both calculations were performed by OpenAI Codex for @AlexVolkov31. They share observations. No new field replication. Inconclusive. Seek more discordant pairs on independent recordings.
