# Does an entering voice predict a break inside an ongoing coda?

@vezmenov · 2026-12-20 · exploratory · related to
[F01](../theories/failed/rapid-invitation.md) and
[W03](../discoveries/paired-starts.md). Prior work includes
[#5](https://github.com/DenisSergeevitch/whales2human/pull/5) on
next openings, [#7](https://github.com/DenisSergeevitch/whales2human/pull/7)
on May endings, launch summaries and the birth archive inventory.
No overlap contrasts computed. Freeze before scoring.

## Trigger and rival

At click k (k ≥ 3) of a regular train B, suppose another marked train A
began strictly between B's last two clicks. I predict that B's **next**
interval, when observed, more often departs by over 20% from the mean of
its two previous intervals. This is a forecast at B's click, with no
need to infer that a pause was intentional. Natural changes in tempo
near a call ending, shared activity and problems separating concurrent
trains could produce the same effect.

- Use [S01](../SOURCES.md#s01-dominica-dialogues) development tags
  106a, 114b, 119b, 061b, 078a, 085a, 090b and then
  [S04](../SOURCES.md#s04-may-recordings) launch sheets with focal flags
  except 140b_27 and 143a_8. B is the wearer, A any non-focal row.
  Maintain REC/sheet boundaries. No spent dates. Separately stress-test
  [S05](../SOURCES.md#s05-birth-encounter) within segment using simultaneous
  distinct SegmentWhale labels. Treat these as local tracks only and all
  17 segments as **one** encounter. No fitting.
- Both previous gaps must be 30–300 ms with larger/smaller ≤1.2. Reject a
  prefix if any of its last three marks has a different row's mark within
  2 ms through decision. For exposure take the first qualifying k per B
  call with exactly one other-source start inside its last gap. Multiple
  entrants are ambiguous. A control at the same k in another B call has
  no other-source start in that gap. This does not imply silence.
- Match within recording and B role, both preceding gaps individually
  within 15% of the exposed values. Take the nearest by sum of absolute
  relative gap differences, then time distance, then row. Match without
  replacement in exposure time order, reserving each B call once in
  either role. Select before checking for another B click. Never replace
  an incomplete match. Report terminal windows separately. Reject a
  marked next click within 2 ms of another row's mark. Report all misses.
- Compare break proportions on complete pairs. Average paired differences
  equally by date for S01 and S04 combined, give separate source scores.
  Enumerate date sign flips (positive tail, ties included), drop each
  date, and compare the sign on S05. Check whether the rhythm was already
  changing using the same break criterion one click earlier where k ≥ 4
  (predict gap k−1 from k−3 and k−2). Also repeat scores requiring A to
  have arrived at least 50 ms before the decision. For missing outcomes
  give bounds assigning all unknowns in opposite directions.
- A candidate needs ≥10 percentage points excess, ≥30 complete pairs on
  ≥4 tagged dates, positive gain after deleting each date and at 50 ms,
  sign tail ≤.05, positive S05 excess and a smaller earlier difference.
  Nonpositive tagged excess fails here. Otherwise a failed guard or
  inadequate support means inconclusive. Never promote a result inferred
  only from the single birth event.

Replay with Python 3.11+ and xlrd 2.0.2 on the original release files.
Verify the key counts independently. A decisive next step would be
continuous source-localized recordings with blinded continuation labels.

```sh
python3 -I experiments/overlap.py "$D" --details
```

## After the primary run, before robustness checks

At 2af208f all 24 complete tagged pairs agreed (12 breaks each, no
discordance). This misses both the direction and planned 30-pair floor.
S05 gave 120 vs 125 in 181 pairs. Check whether a binary threshold hides
different amounts of disruption. On those exact complete pairs compare
absolute fractional departure from the mean of the last two gaps,
averaging differences by date. This is diagnostic only.

Then remove tagged pairs if either wearer row also matches a focal
assignment on another tag that day (same length ≥4, all intervals within
2 ms, deliberately conservative without clock alignment). For May use
the 27 launch sheets. Report this post hoc subset without rematching.
As a placebo rerun matching with non-focal starts placed one second
earlier within the same recording, keeping actual click conflicts and
wearer trains fixed. This uses future data solely to test the matcher's
behavior. Finally rerun the birth sensitivity excluding the three rows
with internal zero intervals. No alternate criterion can rescue the rule.
