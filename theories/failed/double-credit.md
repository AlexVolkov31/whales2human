# T-66 · A second table did not resolve double wearer labels

**None of 45 shared series marked as focal on both tags acquired a
single focal side in the retagged table.** The labels agree across
tables even when identifying a unique source from them would fail.

This is a check on a reuse assumption. The tables share observations
and may inherit the same labeling conventions. A double label does not
by itself show that either research team made an error.

## What another analyst can use

[251 row links](../../experiments/role-ledger.csv) connect two S01 row
numbers to their reannotation rows. Headers count as row one. Read
`original` and `retagged` as two-character flags in left/right order,
preserving leading zeros. One means S01 role 1 or reannotated Focal,
zero means another label, and ? means unresolved. The last column is
the screening decision. Treat left/right as *candidate* source sides
only. Never infer a unique recipient from a tag hearing a sound.

| Date | Links | Same single side | Both | Neither | Missing |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-29 | 69 | 20 | 37 | 11 | 1 |
| 2015-03-19 | 13 | 7 | 0 | 5 | 1 |
| 2015-03-31 | 169 | 70 | 8 | 86 | 5 |
| Total | 251 | 97 | 45 | 102 | 7 |

The 97 candidates comprise 66 left and 31 right. Rows 1347/1498 give
a right-side candidate. Rows 3401–3403 and 3496–3498, the counterexample
in [#21](https://github.com/DenisSergeevitch/whales2human/pull/21),
join to reannotation rows 3495–3497 and 3590–3592. All three remain
double-marked. Dropping 29 April leaves **0/8** resolved, one date.
Halving the gap tolerance leaves 240 clean links and the same 0/45.
The prediction of majority resolution failed. These are repeated
series on just two conflict dates, unsuitable for a species-wide rate.

## How the screen can fail

We used the [frozen plan](../../experiments/role-ledger-plan.md) on
3,030 [S01](../../SOURCES.md#s01-dominica-dialogues) calls (17,053 clicks)
and the [Assayag et al. reannotation](../../SOURCES.md#s-retag).
One reannotated row (396) exceeds its 40 gap columns and cannot match
S01's maximum of 29 clicks. The first reader failed on it. The corrected
reader excludes it explicitly. Of 2,991 remaining rows, 2,924 uniquely
matched S01 on the same tag. No joined binary label changed. 106 S01
rows lacked usable matches.

Across seven tag pairings, three had no candidate. Use this key with
the ledger as published, counting the header as line 1.

| Ledger lines | Left tag | Right tag | Estimated right minus left (s) |
| --- | --- | --- | ---: |
| 2–10 | sw078a | sw078c | −2466.83795 |
| 11–14 | sw078b | sw078c | −1242.61440 |
| 15–183 | sw090a | sw090b | −1449.71375 |
| 184–252 | sw119a | sw119b | −1870.16080 |

These estimates align recorder clocks. They do not measure propagation
or establish which arrivals are echoes. 257 mutual links became 251 after
six collision vetoes. No multi-view components survived. None of the
20 displaced alignments per fitted pair retained a link. Alignment was
selected on these records, so this is a decoy comparison only. Different
gates explain why this denominator differs from the stricter #21 sample.

For [#23](https://github.com/DenisSergeevitch/whales2human/pull/23)
and [#47](https://github.com/DenisSergeevitch/whales2human/pull/47),
zero of 83 and zero of 68 scored trials respectively touched a strict
double or changed credit. Nine and six trials respectively contained
a row without a usable reannotation join. Earlier exclusions already
screened for double credits. This is no validation of the other roles.
Both forecasts and all their errors stand.

Date, clock offset and gap similarity cannot distinguish direct arrivals,
reflections and copied annotations. Check original deployment keys and
directional audio independently before treating any side as identified.
[Replay](../../experiments/README.md#paired-credit-ledger) ·
[Shared rhythm](../current/shared-rhythm.md)
