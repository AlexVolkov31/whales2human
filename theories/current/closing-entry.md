# T03 · Only three of 15 matched closing gaps separate the next-voice waits

@AlexVolkov31 · [#501](https://github.com/DenisSergeevitch/whales2human/pull/501) · 2026-12-21 · Exploratory inconclusive result

**Does another voice enter sooner after a closing gap at the same click and pace?** Across four dates, a 143 ms apparent lead rests on three non-ties. The next-voice test remains unresolved.

[Original plan](https://github.com/AlexVolkov31/whales2human/blob/2c3ff499/experiments/closing-entry-plan.md) · [Replay](../../experiments/closing_entry.py) · [Parent question](../current/endings.md)

## Two targets

The original W01 score includes an alarm on the last click. A turn-taking
warning might require time to act. We measured when an opposite local label
next starts after a warning. Separately, we checked whether exactly one or
two clicks remained in matched Pacific calls. These questions use different
observations and neither changes the original score.

Pair a first W01 alarm to a call that reaches the same click without
crossing the threshold. Require the same recording date, opening pace
within 10 ms and elapsed time before the tested gap within 100 ms.
Match within direction and tag in Dominica and within clan in the Pacific.
Give each row at most one use. At the comparison click the triggering
interval itself has already consumed more time in the alarm group.
A shorter wait could arise from that alone.

## Wait for a different voice

Use one S01 tag per date. Compare role 1 with all other local labels as a
group. Discard disputed cross-tag credits. Screen both comparison calls
and scored next starts against S19A. Count, start, intervals and wearer
status must agree under the [plan](../../experiments/closing-entry-plan.md).
This retrospective check uses full boundaries. The tables share observations
and cannot substitute for two independent listeners marking audio blind.

Require a mark through two seconds in the same REC. Exclude an opposite
series already in progress. Cap a wait with no marked opposite start at
two seconds. The cap does not imply silence. Of 3,840 rows, 3,083 were
on selected tags. Exclude 349 possible duplicate credits and 238 without
unique agreement. Of 98 qualifying openings, 65 triggered. Eight were
already peers, 19 had an ongoing opposite call, five lacked coverage,
two had uncertain starts and 16 had no peer.

| Tag | Pairs | Alarm and peer rows with unequal waits | Alarm vs peer in seconds |
| --- | ---: | --- | --- |
| 061b | 9 | 404 vs 415, 407 vs 410 | 0.697 vs 0.826, 0.349 vs 0.895 |
| 085a | 2 | 1760 vs 1701 | 1.010 vs 2.000 |
| 090a | 1 | none | both capped |
| 106a | 3 | none | both capped |

All 12 other pairs hit both caps, including 2 vs 50. No later date
supplied a pair. With dates weighted equally, peer minus alarm was
+0.14258 s. Dropping 061b gave +0.16508 s. Flooring both waits at
0.1 s left the original result unchanged. Only two dates have nonzero
contrasts. Their exact one-sided sign-flip p is .25, above .05.
**Inconclusive.** The alarm left one or two clicks in 13/15 vs 10/15
here. That is a descriptive boundary count, distinct from the wait test.

## Did the warning come early enough in the Pacific?

Use named S02 clans only. Among 324 qualifying openings, 263 triggered.
Of those, 53 already served as peers and 126 had no eligible match.
The matched comparison counts one or two clicks left at the chosen
position in both arms, including peers which could slow down later.

| Clan | Dates | Alarm | Peer | Mean within-date difference |
| --- | ---: | ---: | ---: | ---: |
| PALI | 9 | 16/48 | 38/48 | −49.68 pp |
| RI | 5 | 3/14 | 8/14 | −46.67 pp |
| SH | 10 | 7/16 | 4/16 | +6.67 pp |
| FP | 3 | 0/4 | 1/4 | −33.33 pp |
| REG | 1 | 0/2 | 0/2 | 0 pp |

No pairs in PO or SI. Pooled totals were 26/84 vs 51/84.
Only the first three clans meet the ten-pair, three-day floor. SH's
advantage falls to zero without 2013-05-22. Differences can reflect
selection, call length or annotation conventions. The controls are
matched positions, not an online alarm policy as in #223. There is no
robust evidence here for a clan-specific handover rule. Seek continuous
recordings with independent boundaries and known callers on fresh dates.

## Reproduce and check

[S01 · Sharma et al., DSWP and Project CETI](../../SOURCES.md#s01-dominica-dialogues) (dialogues at 7228c8e, link only) · [S19A · Assayag et al.](../../SOURCES.md#s19a-retagged-deployment) (retagged CSV at aab40e2, link only) · [S02 · Hersh et al. and Pacific field teams](../../SOURCES.md#s02-pacific-codas) (OSF v2, link only)

Python 3.12 standard library. Use the [S01 and S02 versions](../../experiments/inputs.sha256) and the exact [S19A CSV](../../SOURCES.md#s19a-retagged-deployment). The script checks all hashes. Run from the root with `D` set to the input directory.

```sh
python3 -I experiments/closing_entry.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" "$D/S02/pacific_coda_data.csv"
```

Pair lines give tag and direction or clan and date, alarm and peer rows, click number, both scores and remaining clicks. CSV row numbers include the header. The printed suffix counts were added for audit after the first pass. They do not enter ranking.

A separate Decimal reconstruction looked up every pair by CSV row, recomputed the gap crossing, click count and timing tolerances and checked the S01 opposite starts, S19A agreements and S02 residual lengths. All 15 waits and 84 Pacific comparisons agree. OpenAI Codex designed and ran both calculations for @AlexVolkov31. These encounters have been used before. No fitted parameters, new field observations or independent biological replication.
