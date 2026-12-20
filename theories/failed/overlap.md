# T-11 · Does another voice interrupt a regular train?

**The next gap broke pace in 12 of 24 overlapping cases and in the
same 12 of 24 matched controls.** Hearing another series begin would
not have distinguished the breaks in these pairs. Only 24 pairs had
two usable continuations, below the planned 30. This is a failure of
a particular forecast on tagged recordings. The general question
remains open.

## Put a second voice between two clicks

A tag wearer B has made at least three clicks. Its last two gaps are
30–300 ms, the larger at most 1.2 times the smaller. At the latest click
ask whether a different source A started a series inside the last gap.
If so, predict that **the next gap** will differ by more than 20% from the
mean of those two preceding gaps. This concerns an ongoing series, whereas
[W03](../../discoveries/paired-starts.md) concerns two new starts and
[F01](rapid-invitation.md) concerns rapid repeats in sustained trains.

The strongest rival is an ordinary change at a familiar point in the
rhythm. In the same recording find another call by the same local role
at the same click number, with both preceding gaps within 15% of the
exposed values and no other start marked inside the latest gap. Match
on the two gaps, then proximity in time, before inspecting either next
click. No call supplies two scored outcomes. A reference can come from
later in the recording. Only the exposure rule is prospective.

| [S01](../../SOURCES.md#s01-dominica-dialogues) example | Previous gaps, ms | Next gap, ms | Result |
| --- | ---: | ---: | --- |
| Row 417, row 418 enters 146.5 ms before click 3 | 283.9, 289.4 | 140.8 | Break |
| Matched row 425 | 248.8, 261.1 | 166.6 | Also a break |
| Row 1792, row 1793 enters 129.4 ms before click 4 | 137.6, 132.8 | 150.4 | No break |
| Matched row 1794 | 139.6, 131.5 | 144.7 | Also no break |

The first pair shows how an apparent reaction can arise in a control.
The second is a missed prediction even with over 100 ms of lead.
Row numbers include the header.

## What survived the checks?

| Tagged date | Complete pairs | Breaks with entry | Breaks in controls |
| --- | ---: | ---: | ---: |
| 2014-04-16 | 1 | 0 | 0 |
| 2015-03-02 | 14 | 7 | 7 |
| 2015-03-19 | 1 | 1 | 1 |
| 2015-03-26 | 4 | 1 | 1 |
| 2018-05-20 | 4 | 3 | 3 |

The date-balanced excess is zero against a planned +10 percentage points.
All 32 date sign flips tie. With no discordant pairs the test has no
ability to separate the directions. Removing any one date, including
March 2, leaves zero. With ≥50 ms lead both sides break in 9/12 pairs.
Where we can look one interval earlier, both break in 1/12. The earlier
check is constrained by selecting regular prefixes.

The [additional checks](../../experiments/overlap-plan.md#after-the-primary-run-before-robustness-checks)
were specified after seeing the tie. Even before thresholding, the
absolute deviation from prior pace was on average **0.22 percentage
points smaller** with entry, weighting dates equally. Screening either
wearer row for possible double credits on another tag (equal length,
at least four clicks, all gaps within 2 ms) removed no complete pair.
Moving non-focal starts one second earlier as a placebo left only five
complete pairs, 4/5 breaks on both sides. A future mark cannot be used to
make the actual forecast.

### How many comparisons disappeared?

The [S01](../../SOURCES.md#s01-dominica-dialogues) development subset uses
one tag per date. [S04](../../SOURCES.md#s04-may-recordings) uses the
launch inventory less eight unassigned sheets, [140b_27](../../discoveries/paired-starts.md)
and 143a_8 (also excluded in [#3](https://github.com/DenisSergeevitch/whales2human/pull/3)).
We use
role 1 or Focal 1 as wearer, other assigned roles as potential entrants.
These labels precede the timing comparison. The [S01 team](https://pmc.ncbi.nlm.nih.gov/articles/PMC11076547/)
used acoustic properties for source attribution. We cannot check every
echo, identify the sender or demonstrate hearing from these annotations.
We compare arrivals on one clock. The six spent dates were excluded.

Of 2,852 calls (16,134 marked clicks), 1,088 were assigned to wearers.
Among candidate positions, 2,201 failed regularity, 65 had conflicting
marks, 1,820 qualified as potential controls and 45 as entries. Four
entries lacked a match and three calls had already been used. Of 38 pairs,
ten ended on both sides in the annotation and two on the exposed side
only. Two further exposed continuations had competing marks. No usable
pairs remained for April 24 or 29, March 31 or May 23.

The missing cases matter. Assigning every unknown continuation against
or in favor of the rule gives **−50.57 to +41.41 percentage points**
across seven dates with matches. These extremes are sensitivity bounds,
not confidence limits. A marked end may have no next interval at all.
Missing annotation cannot establish silence.

### One different encounter

The [July 2023 birth recording](../../SOURCES.md#s05-birth-encounter)
offers a separate stress test using different simultaneous
`SegmentWhale` labels within a segment. These are track labels only.
Automatic grouping of overlapping pulses may itself alter the measured
gaps. All 17 segments together count as one encounter.

Among 5,731 rows (31,367 timestamp slots including three internal zero
gaps), 422 first eligible entries gave 382 matches after 30 unmatched and
10 reserved calls. Of those, 181 had two usable continuations. Breaks
occurred in **120/181 vs 125/181**, with 13 exposed-only and 18
control-only breaks. With ≥50 ms lead the counts are 97/138 vs 101/138.
Omitting rows 898, 3123 and 3546 with internal zero gaps did not change
the totals. This single event cannot supply independent dates or rescue
the underpowered tagged comparison.

**Next test.** Obtain independent overlapping calls from localized sources
and blind the person marking continuations to the entering voice. Score
whether the call ends separately from the next gap if it continues.

[Plan](../../experiments/overlap-plan.md) · [Reproduce](../../experiments/README.md#ongoing-trains) · [PR #11](https://github.com/DenisSergeevitch/whales2human/pull/11)
