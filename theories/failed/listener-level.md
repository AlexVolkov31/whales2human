# T-112 · Does the other whale shift toward the caller's depth?

**The fixed adjustment never improved a forecast in ten windows.**
The mean absolute error across windows rose from 0.167 m to 0.458 m.
Nine forecasts worsened and one stayed the same. This rejects a
specific size and time scale of response in these recordings.

## Hold one level fixed

In [#49](https://github.com/DenisSergeevitch/whales2human/pull/49)
a shrinking depth difference could come from the presumed caller.
The [new plan](../../experiments/listener-level-plan.md) freezes that
animal's depth at click five and scores only the other tag. Use
[S01](../../SOURCES.md#s01-dominica-dialogues),
[S06](../../SOURCES.md#s06-depth-and-posture) and the
[T-66 paired ledger](https://github.com/DenisSergeevitch/whales2human/pull/66).
The first two gaps must each be at least 1.5 times the last two
of the opening four gaps. Each pair is within a factor of 1.5.
The shape must appear on both views.

Use each tag's own fifth-click clock, 10 Hz pressure and a trailing
five-sample median. Continue the other tag's previous five-second
depth change for another five seconds, bounded at the surface. Compare
with an extra 0.5 m toward the initial caller level, capped there.
If already projected to reach or cross it, leave the prediction alone.
The assignment is retrospective. Ledger construction used complete
series and annotation agreement. This is not a live detection test.

## What survived

Of 97 candidate links with one consistent focal side, 31 failed the
shape test, 16 had an intervening start, 36 had under 2 m separation
and four had overlapping windows. No additional conflict or coverage
loss. Each retained window is counted once. The dates and field
recordings overlap earlier work.

| Date | Windows | Prior motion error (m) | Adjusted error (m) | Previously steady | Moved toward level |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-29 | 3 | 0.094 | 0.417 | 3 | 0 |
| 2015-03-19 | 2 | 0.304 | 0.740 | 1 | 0 |
| 2015-03-31 | 5 | 0.156 | 0.369 | 2 | 0 |

Among the six changing depth by less than 0.5 m beforehand, none
moved at least 0.5 m toward the frozen depth in the next five seconds.
Equal-date error saving was **−0.324 m** against +0.10 m required.
Deleting each date left −0.379 to −0.268 m (−0.379 without March 31).
Moving both clocks 30 seconds earlier left eight windows with enough
separation. On these, actual saving was −0.343 m vs −0.279 shifted.
The control can contain other calls.

## Could the assumed step simply be too large?

For rows 1498/1347, error rose from 0.064 m to 0.436 m. For 2275/2563
both forecasts gave 0.247 m. A [post hoc sign check](../../experiments/listener-level-direction.md)
ignores magnitude. The residual from prior motion pointed toward the
initial caller level in six of ten windows, away in four. This small
imbalance does not support tuning the response size on these data.

A second implementation checked all windows, sensor medians, forecasts,
shifted errors and residual signs from the source files. Few encounters,
source ambiguity, shared swimming and unknown sound paths remain.
Vertical displacement does not measure horizontal approach. A follow-up
needs independently identified pairs with range and bearing as well as
depth on new dates.

[Windows](../../experiments/listener-level-windows.csv) ·
[Replay](../../experiments/README.md#movement-toward-a-caller) ·
[Related track](../current/dive-intention.md)
