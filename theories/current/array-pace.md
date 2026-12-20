# T02 · Does another train help time the next sonar pulse?

**Inconclusive.** Only two of five reserved dates yielded verifiable
forecasts, 25 in all. Moving a forecast slightly in the direction of
the other train's recent pace change made it worse on both. No reserved
case passed both of our toughest checks on assignment. These recordings
cannot settle whether one whale adjusts to another.

## Two views of a pulse

We used [WhaleSonic](../../SOURCES.md#s09-whalesonic), one minute on
15 December 2023 for development, then the first three minutes of one
recording on each reserved date. The archive reports sperm whale activity
in these recordings. Other species occur too. Each pulse here is an
acoustic detection. Source identity, direct paths, species and reception
by a particular whale remain uncertain. Buoys are simultaneous views.
[F01](../failed/rapid-invitation.md) supplied the warning that arrival
order can change with receiver. Its dated example is excluded. We cannot
rule out overlap with its unspecified excerpts.

At the primary buoy, compare a pulse waveform across four hydrophones.
The three relative lags give a direction signature. Follow a path by
proximity of signatures. Require **two** different paths with several
previous pulses each, separated on a second buoy too. For each train,
look for its own pattern of gaps across buoys at one consistent delay.
Reject ambiguous cross-buoy matches and histories with three aligned
pulses under a common shift. No requirement that the two trains keep
time with one another.

At 10 ms after a pulse of train B, predict the gap to its next pulse.
Use the median of B's last three regular gaps. The challenger moves it
by one tenth of A's latest fractional deviation from A's preceding
three-gap median, capped at a 2% move. Both pulses and matches must be
available by forecast time. Compare the opposite sign and an equally
small move based on B's own latest gap relative to its median. Follow
the **first** return on the B path through 1.5 s, requiring a witness
within 4 ms of the projected cross-buoy delay. Missing pulses can mean
missed detections or broken tracks. We cannot score silence.

See the [original plan](https://github.com/vezmenov/whales2human/blob/9e6b6bbd085de732d815fab33132de9113272a8c/experiments/array-pace-plan.md),
[decision history](../../experiments/array-pace-plan.md) and
[replay](../../experiments/README.md#two-buoy-pace-test).

## What survived

Counts after merging nearby peaks on the same path. B is Rec-B,
witness Rec-D except on 1 December when Rec-A replaces a buoy missing
a channel. After the two pulse counts, the next four columns are
successive exclusions of primary pulses. The final three split issued
forecasts. No matched return was already present by forecast time.

| Date | B pulses | Witness pulses | Edge | Short or irregular | B unconfirmed | No usable A | Issued | No return | Unconfirmed return | Scored |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dec 15 development | 384 | 327 | 12 | 228 | 47 | 47 | 50 | 2 | 16 | 32 |
| Dec 1 | 1,628 | 2,264 | 48 | 1,434 | 99 | 41 | 6 | 2 | 0 | 4 |
| Dec 7 | 748 | 600 | 31 | 716 | 1 | 0 | 0 | 0 | 0 | 0 |
| Dec 24 | 928 | 766 | 24 | 894 | 3 | 7 | 0 | 0 | 0 | 0 |
| Jan 1 | 1,308 | 804 | 58 | 1,056 | 147 | 47 | 0 | 0 | 0 | 0 |
| Jan 11 | 976 | 725 | 35 | 655 | 112 | 140 | 34 | 3 | 10 | 21 |
| **Reserved** | **5,588** | **5,159** | **196** | **4,755** | **362** | **235** | **40** | **5** | **10** | **25** |

Primary and witness peaks above threshold numbered 1,009 and 1,154
in development, 10,930 and 11,484 on reserved dates before waveform
and path filters. The 25 scored pulses came from nine unordered pairs
of local paths. Paths restart each minute and can split or switch.
Neither the number of paths nor the number of pulses counts animals.

## Absolute timing error in milliseconds

| Date | B median | Add A | Opposite | Add B's own change | A wins vs median |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dec 15 development | 98.164 | 97.783 | 99.770 | 93.149 | 18/32 |
| Dec 1 | 68.155 | 69.310 | 67.000 | 63.486 | 1/4 |
| Jan 11 | 22.525 | 22.600 | 22.743 | 21.612 | 7/21 |
| **Equal weight per scored reserved date** | **45.340** | **45.955** | **44.872** | **42.549** | **8/25 pooled** |

Only January 11 reached 20 returns. The plan required four such dates.
Omitting one scored date left −.075 or −1.155 ms saved. Removing one
local path in either role gave −2.372 to −.238 ms on December 1 and
−.953 to +2.206 on January 11. The upper tail for rotating A changes
among the same opportunities within date was .691 (999 draws plus one).
It was .650 before correcting the minute sort order from 0, 120, 60 to
0, 60, 120 seconds. All 25 individual forecasts were unchanged. Shifts
test alignment conditional on selection and can break common activity.

On December 1 at 32.57961 s, B returned after 700.36 ms instead of
707.47. A had slowed, moving the forecast the wrong way to 711.05.
On January 11 at 53.69322 s, adding A reduced the error from 17.57 to
4.65 ms. At 71.37293 s, it increased the error from 16.93 to 20.67.
Times are from recording start at Rec-B.

## Challenges to the assignments

- With full matching histories and no intervening witness pulse, 13
  development cases saved 3.477 ms and eight January 11 cases lost
  1.274 ms. No December 1 cases remained. Assuming every unverifiable
  forecast had a true gap, its gain lies within plus or minus the
  size of its adjustment by the triangle inequality. The possible
  means over all issued forecasts span −1.491 to −.049 ms on December
  1 and −1.265 to +1.173 on January 11.
- Post hoc, retiring all competing tracks on ambiguity cut ambiguous
  primary starts from 2,066 to 213. It gave 42 forecasts but the same
  25 scored returns and errors. December 7 and 24 still yielded no
  forecasts. One on January 1 lacked a return. Development stayed at
  32 scored with the same errors.
- Fourteen January 11 cases involved the same two paths in minute two.
  Their between-buoy delays differed by at most 5 ms. Dropping all
  such close delays left four cases on December 1 (−1.155 ms) and
  seven on January 11 (+2.206 ms). None also had full witness coverage.
  Similar delays do not prove a common source. They give little
  additional evidence of separation. Direction alone can track
  reflections and geometry can change measured pace.
- An independent calculation filtered the raw excerpts with direct
  filter coefficients and a separate local maximum and correlation
  search, reconstructed both pace histories for every scored forecast
  and located the return on both buoys. All 57 baseline and updated
  errors agreed to the reported precision. This checks calculation,
  not biological assignment.

A stronger test needs separate locations before the forecast from
three or more synchronized receivers, with enough independent dates
and explicit uncertainty for the first direct arrival. Even then,
coordinated foraging could explain a shared pace. The
[question about social series](shared-rhythm.md) remains open.
