# T02 · Can a similar opening predict who starts next?

**The similarity score improved the forecast on just one of five dates.**
Imagine that a tagged whale makes a series of clicks. Another voice then
starts with much the same rhythm, perhaps faster. Can we use that resemblance
to predict that the tagged whale will be the next to start a call?

In 68 eligible cases the next recorded start carried the wearer's label
47 times. The other 21 had the incoming label in 16 cases and a third
label in five. This descriptive breakdown alone says nothing about whether
similarity helped. The wearer could often be next whatever the rhythm.

## Put both forecasts on the same clock

The [plan](../../experiments/shape-return-plan.md) was committed before
constructing the outcome table. We reused [Sharma et al.'s S01 dialogue
annotations](../../SOURCES.md#s01-dominica-dialogues). Within each clip B
is the wearer (local role 1 in the project convention), A any other role.
The labels come from the archive, independently of the match. They can
pool animals. The earlier B is the most recent within eight seconds.

Compare the first four clicks in each opening. Divide the three gaps by
their total. An opening with gaps of 100, 50 and 50 ms therefore matches
one of 200, 100 and 100 ms perfectly. Similarity is the sum of the smaller
share at each position, equivalent to the formula in the plan.

At one second after A starts, predict the probability that **B has the
next marked start**, given such a start within eight further seconds.
The baseline already knows both rhythms separately, their speeds, recent
activity, the order and spacing of starts, and A's clicks so far. The
second model adds only their similarity. We fitted both on other dates.
A lower mean squared probability error (Brier score) is better.

| Test date | B next / scored | Baseline | With similarity | Gain |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | 4/7 | 0.225176 | 0.228705 | −0.003529 |
| 2014-04-29 | 1/2 | 0.497124 | 0.500003 | −0.002879 |
| 2015-03-02 | 35/46 | 0.195109 | 0.201222 | −0.006113 |
| 2015-03-26 | 6/10 | 0.217090 | 0.214821 | +0.002270 |
| 2015-03-31 | 1/3 | 0.076831 | 0.088404 | −0.011573 |
| Equal weight per date | 47/68 total | **0.242266** | **0.246631** | **−0.004365** |

24 April 2014 and 19 March 2015 had no scored opportunities. The
planned minimum gain was +0.005. The median slope was positive (+1.290)
but only one date improved (one-sided sign reference 31/32 = 0.969).
The sign comparison is descriptive. Training sets overlap and the
68 opportunities came from 18 clips and 62 different B history rows.

## Attempts to defeat the comparison

- **Wrong pairings.** In the 64 cases with another trial in the clip,
  replacing B's rhythm in the similarity term with every cyclic shift
  increased error slightly, 0.253283 to 0.253956. Average over shifts
  first, then rows per date and finally dates. Individual features stayed
  fixed. The true pairing beat this control but missed the baseline test.
- **Dominant date.** Removing 2 March and refitting reversed the gain.
  Error fell from 0.370251 to 0.357407 across 22 cases (three of four
  dates improved). The median slope also reversed to −0.590. Predictions
  were sensitive to which dates were used. This smaller subset falls
  below the planned coverage threshold.
- **Already calling.** Four A calls continued past the forecast clock
  despite the 100 ms gap. Removing these and refitting gave 0.246014
  versus 0.249088. This diagnostic deliberately used later information.
- **Concrete misses.** Rows 2312/2314/2315 had similarity 0.972. Adding
  similarity raised B's probability from 35.4% to 38.4%, yet role 2
  started again. Rows 1909/1910/1911 had similarity 0.993 and B did
  start next. On rows 1174/1176/1177 the estimate fell from 31.0% to
  27.6% despite similarity 0.969, and B was next. All numbers count the
  CSV header as row one. [Replay every forecast](../../experiments/README.md#opening-similarity).

## Coverage and limits

One preselected tag per development date supplied 13,973 clicks in
2,491 calls in 103 REC clips. Other same-day tags served only to flag
45 potentially disputed wearer credits. Equal-length patterns with
all gaps within 2 ms can also coincide by chance. The six spent dates
were excluded.

Of 1,525 incoming starts, sequential exclusions were 5 ties, 785 with
no recent B, 7 ambiguous B histories, 295 with an earlier call ongoing,
221 with another start by the clock, 79 incomplete openings, 52 with
a click in the last 100 ms and 11 competing opening marks. Among the
70 remaining, one lacked a later mark, one was late and none had an
ambiguous target. Each of the 68 target rows counted once.

This is an exploratory failure of one added feature. [PR #23](https://github.com/DenisSergeevitch/whales2human/pull/23)
predicted waiting time. [#33](https://github.com/DenisSergeevitch/whales2human/pull/33)
uses a particular split rhythm. [#35](https://github.com/DenisSergeevitch/whales2human/pull/35)
illustrates the overlap problem. The reused data cannot independently
replicate any of them. Recorder arrival times, 10 ms collision screens
and retrospective credit checks cannot establish direct paths, exclude
all echoes or show that B heard A. There is no inference about silence,
deliberate imitation or whom a whale addressed. For the [open question](../current/shared-rhythm.md)
we need new, independently identified pairs with continuous coverage
and simultaneous movement records.
