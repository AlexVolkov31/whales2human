# T-97 · Does an overlap predict a repeated rhythm?

**The forecast failed.** In 15 matched comparisons, the marked wearer
repeated its previous pattern 11 times after overlap and 9 times after
a slightly later entry. Both extra repeats came from one date. With
no row shared across the two sides of a pair, the counts were 6/8
and 6/8. This concerns local role labels and annotated returns.

## What was available

We followed the [plan](../../experiments/overlap-return-plan.md) on
[S01](../../SOURCES.md#s01-dominica-dialogues), one development tag
per date. We knew the initial entry counts and previous analyses on
these recordings. No training or use of the six spent dates.

Take a previous wearer pattern P, its next pattern A and a different
role B starting during the last half second of A or up to half a
second after A. Wait until both A's last mark and B's start. Forecast
whether the first following wearer series C repeats A, conditional
on a marked return in eight seconds. The same number of clicks and
all corresponding gaps within a factor of 1.15 count as repetition.
Neither full B nor C enters the match. Assignment and exclusion screens
are retrospective. Boundary marks may only be available afterwards.

Use the same day and tag, A click count, similar A span and whether
A already repeated P. Pair by duration and distance from the boundary,
without reusing controls. Exclude ongoing and crowded starts and
disputed wearer credits as in [#23](https://github.com/DenisSergeevitch/whales2human/pull/23).
A missing mark says nothing about silence.

The related [T-11](overlap.md) measures a gap change within an ongoing
train. Here the target is a later, separately marked return and the
whole pattern has to repeat. These are overlapping source recordings.

## Counts

Of 125 starts near the boundary, one A was short, 16 lacked usable
wearer history, nine had an active earlier series, 18 lacked a scorable
return, 12 had crowded marks and one had disputed credit. No return
was dropped for being underway. The two raw columns below precede
matching. Matched columns share a denominator.

| Date and tag | Overlap | Later | Pairs | Repeats after overlap | After later |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 106a | 1/2 | 1/3 | 1 | 0 | 0 |
| 2014-04-24 114b | 3/3 | 2/2 | 2 | 2 | 2 |
| 2014-04-29 119a | — | 1/1 | 0 | — | — |
| 2015-03-02 061b | 9/15 | 3/11 | 7 | 5 | 3 |
| 2015-03-19 078a | 0/3 | — | 0 | — | — |
| 2015-03-26 085a | 5/8 | 4/6 | 3 | 2 | 2 |
| 2015-03-31 090a | 8/10 | 4/4 | 2 | 2 | 2 |
| Total | 26/41 | 15/27 | 15 | 11 | 9 |

Eight pairs repeated on both sides, three on neither, three only after
overlap and one only after a later entry. Giving each matched date
equal weight yielded **+5.71 percentage points**, below +10 required
and below +6.67 after rotating C by one trial within date. Removing
each date gives 0 to +7.14 points. Removing March 2 gives zero.
Requiring no intervening start on either side left 10/12 vs 8/12.
Rotation is a diagnostic because series within a bout are dependent.

## Two wins from linked comparisons

The [post hoc dependency check](../../experiments/overlap-return-check.md)
was motivated by the independent recount. Row numbers include headers.
A=77 won against A=75, but row 77 was itself the control's C. A=281
won against A=283, its own C. Both pairs reuse part of one exchange.
Removing all seven internally intersecting pairs without rematching
left 6/8 vs 6/8. Greedily preventing reuse across pairs left 5/7 vs
5/7. In the two surviving discordant pairs, 242 beat 949 and 114
lost to 1021. This restriction uses known outcomes and is descriptive.

A second implementation started with consecutive wearer triples and
decimal times. It reproduced all 68 eligible quadruples, histories,
scores, rotations and pair assignments. These recordings cannot
separate repair from routine repetition, uncertain roles, shared
activity, echoes or timing of an ongoing exchange. As in
[#35](https://github.com/DenisSergeevitch/whales2human/pull/35),
avoid confusing overlap constraints with a response. A new test needs
localized voices, independently marked boundaries and disjoint bouts.

[Reproduction](../../experiments/README.md#overlap-and-repetition) ·
[Shared rhythm](../current/shared-rhythm.md)
