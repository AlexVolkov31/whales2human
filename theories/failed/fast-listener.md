# F05 · Do five fast clicks predict another whale moving deeper?

**The fast opening did not improve the forecast.** After a series attributed
to another whale, the shallow tag wearer was at least 3 m deeper 20 seconds
later in **0 of 9** fast cases and **2 of 28** slower ones. Both movements
came from one tag on one day. The prediction failed on these recordings.
There is too little independent evidence to tell how often it works elsewhere.

This tests a short movement within [T01](../current/dive-intention.md).
[W02](../../discoveries/dive.md) concerned the caller staying submerged.
Its 42/45 score cannot be transferred to a listener. The
[plan](../../experiments/listener-plan.md) borrowed that opening and the
20-second comparison from [F02](descent-command.md). All seven development
dates had been studied before. The six spent dates were left out.

## What could we predict at click five?

Start the clock when the fifth click reaches the wearer's tag. Fast means
less than half a second from the first click to the fifth. Compare with
all slower openings. Use the change in filtered depth from that moment
to 20 seconds later, even if the wearer went deeper and returned in between.

The first forecast uses the wearer's depth, vertical speed, pitch, change
in pitch, time shallow and counts of recent annotated starts by the wearer
and others. The second adds only whether the opening was fast. Each date
is predicted from the other dates. Lower Brier scores mean smaller squared
errors in the predicted probabilities. We give each scored day equal weight.

| Date in March 2015 | Fast, deeper / total | Slower, deeper / total | History | With speed of opening | Gain if this day is removed and models refit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 0/1 | 2/12 | .153846 | .153846 | 0 |
| 19 | 0/1 | 0/4 | .015099 | .021127 | +.001489 |
| 26 | 0/2 | 0/5 | .005630 | .008131 | +.000468 |
| 31 | 0/5 | 0/7 | .032016 | .023550 | +.000401 |
| **All** | **0/9** | **2/28** | **.05164771** | **.05166356** | |

The gain was **−.00001585** against a planned minimum of +.01. The estimated
fast effect was negative in three folds and zero in the fourth. When March 2
was held out, there were no positive training cases. Both models gave every
case that day probability zero. At a .5 decision threshold both missed rows
420 and 904 and made no other errors. Removing March 2 leaves 0/24 movements.
The plan required movements on at least two dates to assess generalization.

Sliding the fast labels cyclically within each day and refitting gave a
mean gain of −.000751. Of 999 rotations, 455 did at least as well as the
observed gain (add-one tail .456). This preserves order around a circle
but can move a label between different activities. These are descriptive
checks on four dates, with repeated observations of the same wearers.

## Cases to inspect

Row numbers count the header as one in [Sharma et al.](../../SOURCES.md#s01-dominica-dialogues).
Depth changes come from [Jacobs et al.](../../SOURCES.md#s06-depth-and-posture).

| Row | First five, ms | Depth change | What challenges the prediction |
| --- | ---: | ---: | --- |
| 466 | 247.5 | −4.17 m | The wearer was already rising and ended shallower despite the fast opening. |
| 1902 | 482.7 | +2.76 m | The closest fast miss fell just below 3 m. The threshold is unchanged. |
| 420 | 804.2 | +3.47 m | The wearer starts its own series 174 ms into this opening (421). Another role also enters (422). |
| 904 | 835.4 | +5.27 m | No other click is marked inside the opening. The wearer's mean pitch was already −4.19° at click five, close to the exclusion boundary. |

## Did the listener start first?

Allowing movement already in progress made the sound look useful **in
the opposite direction**. In the 77 reselected windows the slower group
contained all 14 movements. In 12 of those 14 the wearer met the downward
speed or tilt criterion by the **first** arrival. Three further windows
first met it by click five, none with a positive outcome. Of the 30 windows
clear at both checks, 2/21 slower and 0/9 fast went deeper. Changing the
gate also changes which call starts a 20-second window.

| Challenge | Fast | Slower | History | With opening | Day rotation tail |
| --- | ---: | ---: | ---: | ---: | ---: |
| Allow underway | 0/20 | 14/57 | .118174 | .103634 | .002 |
| Substitute tags, original gate | 0/7 | 2/28 | .049151 | .048041 | .174 |
| Substitute tags, allow underway | 0/18 | 14/55 | .132218 | .131711 | .181 |
| Exclude interleaved clicks, original gate | 0/10 | 1/22 | .029539 | .028302 | .115 |
| Exclude interleaved clicks, allow underway | 0/19 | 5/39 | .083344 | .069958 | .001 |

The first two challenges were planned initially. The
[additional checks](../../experiments/listener-checks.md) followed the
unexpected sign. The relaxed gain survives excluding interleaved marks
but shrinks from .01454 to .00051 with the alternate views. Rotating only
within local bouts and the same prior movement state gives a tail of
.095 instead of .002. Only 9 of 46 blocks contain both speeds, leaving
29 of 77 labels free to change. These checks reuse the same recordings.
They cannot establish a reverse signal.

## Who and what counted

We use the [DSWP and Project CETI annotations](../../SOURCES.md#s01-dominica-dialogues).
The [original team](https://pmc.ncbi.nlm.nih.gov/articles/PMC11076547/)
used acoustic direction, channel delay and click properties to distinguish
focal from other sources. Following W02 we take role 1 as the wearer
and higher roles as non-focal. These are retrospective local assignments.
They can pool callers. We could not independently verify direct paths,
echoes, sender motion or individual identities from this table. The clock
measures arrival at the tag, with no assumed travel time to the animal's
ears. There is no proof of hearing or of an intended recipient.

For each date take the tag with most annotated non-focal openings of
at least five clicks. This sampling decision uses the full inventory,
without movement outcomes. The alternate view substitutes the runner-up
where available. A different wearer can change both context and coverage.
We never pool the two views. The 2014 dates (April 16, 24 and 29) yielded
no primary windows. Counting the seven selected views gives 13,891
annotated clicks in 2,453 calls. Remove 860 wearer calls and 271 short
non-focal calls. Of 1,322 remaining prefixes we excluded, in order,

- 138 with competing marks or possible copies available by the fifth click
- 25 without required coverage, including the tag release buffer
- 845 outside the shallow band at some point from 5 s before onset through click five
- 191 with downward speed ≥0.2 m/s or mean pitch ≤−5° at either check
- 86 during the 20 s after an accepted forecast.

That leaves 37 windows. Pressure and pitch came from the
[10 Hz records](../../SOURCES.md#s06-depth-and-posture), using the sample
at or just before each timestamp. We checked pitch over the trailing
second and speed over the trailing five seconds. This can miss a turn
between checks. Counts of recent starts measure annotation activity.
Missing marks cannot establish silence.

**Next test.** On new dates use synchronized tags on both animals and
verify the call on both channels. Seek comparable shallow episodes with
both tempos and actual departures on multiple dates. Measure both animals'
turns before the first arrival and compare with the same history forecast
before interpreting any improvement.

[Replay and checks](../../experiments/README.md#listener-depth) ·
[Log](../../LOG.md#contributions) · [PR #1](https://github.com/DenisSergeevitch/whales2human/pull/1)
