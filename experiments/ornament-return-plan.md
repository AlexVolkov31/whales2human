# Does an extra click on a repeated pattern predict another role entering?

@AlexVolkov31 with OpenAI Codex · 20 December 2026 · exploratory.
We know the prior scores and rows from #110, the pooled chorus
comparison in #115, the role caveat in #116 and the recent #124 title.
Before the join we inspected label format and marginal counts (151 ones
in 3,840 anchors, 55 on six-click rows on the selected tags). No
ornament-by-repeat response counts inspected. No new recordings.

## Direct intersection

Use the seven S01 development tags 106a 114b 119a 061b 078a 085a
090a only. Reconstruct the 46 repeat probes of #110, including its
prior split opening since the last wearer start, dispute and crowding
checks. Attach Sharma et al.'s own ornaments.p flag by original CSV
order at revision 7228c8e. Report flagged vs unflagged wearer-next
counts at two and four seconds from click five, as an audit only.
Do not attribute a return already started to a later click.

Primary: previous repeated base has five clicks and no ornament.
Require each of its four gaps to agree with the corresponding gap
on the new series within a factor of 1.25. Treatment is exactly six
clicks with the flag. Control is exactly five clicks unflagged.
Start the clock at the sixth click and copy the extra gap onto the
control's fifth-click time. Require no next start before or within
10 ms of this clock, and the next mark within eight seconds. Keep the
original #110 gates too. Score a hit if the next voice is the wearer
within two seconds. Also show four seconds as secondary.

## Broader check fixed before the join

Small intersection is likely. Use all local roles, across the same
tags, in the same REC. Pair a cue with its immediately preceding
same-role series even if other roles intervened. Require an unflagged
base of at least three clicks, starting within 15 s before the cue.
Apply the same 1.25 gap rule and exactly one flagged extra vs plain
repeat. Reject other activity in progress at cue onset, start collisions
with another row's click within 10 ms on base, cue or target, and
#23 disputed role-1 credits. Use the very next marked start. Require
the same clock and follow-up gates. Predict any different local role,
including a move away from role 1, within two seconds and secondarily
four. No silence inferred. This nested diagnostic cannot rescue the
primary test.

## Controls and verdict

In each analysis match without replacement, in tag then cue order.
Require same tag, same sender role label, equal base count, same
presence of intervening starts between base and repeat, cue prefix
spans within factor 1.25 and repeat onset intervals within factor two.
Choose minimum sum of absolute log ratios then control CSV row. No
shared base, cue or target within a pair. As a sensitivity keep only
pairs disjoint across the sample. Roles are local labels, not identities.
Report flows, row locators including misses, repeat minus control
hit rates, equal-date gain, all date deletions and a two-sided exact
sign reference on discordant pairs. Compare with moving the paired
outcome to the other side under the sign null. Dependence limits it.
A promising primary result needs >=10 pairs on >=3 dates, >=4
discordances, >=10 percentage points equal-date gain, positive on
every deletion and in disjoint pairs. Otherwise fail or report thin
coverage. Timing, bout position and annotation remain rivals.

Run python3 -I experiments/ornament_return.py S01.csv ornaments.p --rows.
Read only binary flags, never deserialize the external file. Use a
second implementation to check the direct join and matched outcomes.
