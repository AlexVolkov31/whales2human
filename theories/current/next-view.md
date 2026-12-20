# T-98 · Do both tags agree on what came next?

**A concrete mismatch matters for repetition studies.** In S01 rows
3419 and 3514, both views mark a start about 1.575 seconds after an
aligned anchor. Their first four gaps agree within 0.05 ms. One entry
ends at five clicks. The other includes a sixth after a **6.95 s**
gap, spanning two other marked starts (3515 and 3516). We cannot
decide which boundary is right from these tables.

## A clock check without preselecting the next match

Using the [plan](../../experiments/next-view-plan.md), take the
[251 links from T-66](https://github.com/DenisSergeevitch/whales2human/pull/66)
in [S01](../../SOURCES.md#s01-dominica-dialogues). Use the 97 with
a consistent single credited side first. These links already select
near-identical anchor timing, and their sides are provisional.
The very next annotation is selected separately in each REC. It
does not have to be in the ledger or to have a particular role.
This differs from ordering two shared onsets in
[#81](https://github.com/DenisSergeevitch/whales2human/pull/81).

Compare each next-start delay from the local anchor start in two
seconds. Require a later mark at or beyond the horizon on both
streams. This retrospective restriction selects active recordings.
It does not establish continuous annotation. Exclude near ties to
10 ms. Score if at least one side has a start. This includes starts
during the anchor. No forecast of the animal's behavior.

* Timing match means delays within 50 ms.
* Strict agreement also requires identical click counts and all gaps
  within 2 ms. Relaxed uses 100 ms and 5 ms.
* Rotate the right observations one step within each pair of tags
  in left time order for a decoy. Related sequences need not be
  exchangeable. One-sided marks count as disagreement.

| Date | Scored | Timing | Strict | Relaxed | One side only |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2015-03-19 | 2 | 0 | 0 | 0 | 2 |
| 2015-03-31 | 18 | 17 | 12 | 16 | 1 |
| 2014-04-29 | 3 | 3 | 1 | 1 | 0 |
| Total | 23 | 20 | 13 | 17 | 3 |

Eleven anchors lacked boundary support, 63 lacked a next mark in
either stream within the window, and none were excluded for ties.
The broader wearer conflict screen removed no additional anchors.
Three one-sided marks and seven timing matches with count or spacing
differences explain the ten strict disagreements. There was no
identified skip by the rule below in this window.

**Inconclusive under the plan** because only 23 of the required 30
opportunities were available. Equal-date strict agreement was 33.3%
vs zero on rotation. Dropping individual dates gave 16.7–50.0%.
The low mean is sensitive to two tiny groups. In the nested 251-link
sample, 28 lacked boundary support, 181 had neither mark and 42
were scored (27 strict, 38 timing, 33 relaxed, 4 one-sided).
The same data cannot independently confirm this comparison.

## What happens after the anchor ends?

After seeing the above, we [fixed a separate clock](../../experiments/next-view-extension.md).
Start at each anchor's own last click and look eight seconds ahead.
The stricter follow-up requirement removed 28 of 97. Two had neither
mark. Of 67 scored opportunities, **64 matched in time, 47 strictly
and 57 under relaxed limits**. Two were one-sided. Strict counts in
the same date order were 0/2, 38/51 and 9/14. The date mean was 46.3%,
zero on rotation, 32.1–69.4% on deletion, below the planned 90% yardstick.
The broader conflict screen again changed nothing. All 251 links gave
66 boundary losses, ten with neither mark, 135/175 strict and 171/175
timing matches. The windows and samples overlap.

One candidate skip appeared among the 67. After anchors 2113/2399,
row 2114 is a single click 147 ms after the left end. On the right,
row 2400 starts 4.893 s after the end. Its unique strict counterpart
on the earlier side is row 2115, after that single click. This is an
annotation difference. It cannot demonstrate that a whale missed a
call. A different direct path, segmentation, transmission, tag
sensitivity or shared annotation could all affect the comparison.

A decimal recount independently checked every row and both clocks,
including abstentions, skips and rotations. We used three development
dates and no spent dates. Check these two discrepancies on synchronized
raw audio with blinded boundary labels before using the next row as
a biological response.

[Replay](../../experiments/README.md#next-series-across-tags) ·
[Shared rhythm](shared-rhythm.md)
