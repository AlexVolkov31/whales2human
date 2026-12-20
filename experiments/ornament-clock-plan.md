# Does another voice follow the extra click or a clock already running?

@AlexVolkov31 with OpenAI Codex · 20 December 2026 · exploratory.
Follow #125 on other dates. Exclude the entire discovery day, 2 March
2015 (061b). The five pairs there gave 5/5 versus 2/5 within two
seconds. We know #110, #115, #116, #124 and the unmatched development
rows of #125. Before this plan we inspected counts, schemas, missing
roles and hashes. The two constants below are medians from the five
original hits, not fits on the evaluation days.

## 1. Frequency on other dates

Replay the broader #125 comparison without changing its gates.
S01 has the authors' ornament marks. Use tags 106a 114b 119a 078a
085a 090a (development excluding discovery) and 091b 097a 100b 115b
133b 134a (most rows per later day, alphabetic tie). The latter six
are spent for other tests and their aggregate chorus results known.
Score the frozen comparison once, report these groups separately and
never call them unseen. Do not tune the rule on them.

Within REC use the last same-role base within 15 s, at least three
clicks and no ornament. Require each corresponding gap within factor
1.25. A repeat is plain if unflagged with equal count, treated if
flagged with one more click. Apply #125 conflict, active, collision,
matching and common delay gates. Within tag, match controls by role,
length, intervening activity, prefix span and repetition interval
without reuse. Ask whether the next annotated start is another role
within two seconds, four secondary, conditional on a next mark within
eight seconds. Report all row IDs, disjoint pairs, paired sign
reference and date influence. Require ten pairs, three dates, four
discordances, >=10 percentage points average date gain, positive
disjoint gain and positive after every date deletion.

## 2. Timing before selecting on the extra click

In parallel take the eligible one-extra records BEFORE excluding early
starts or matching controls, with the same pre-history and screens.
Take the first other-role start only if it is the very next annotated
start and occurs over 10 ms and up to two seconds after the common
prefix ends. Do not skip intervening same-role starts. Classify
starts relative to the extra click as earlier, within 10 ms or later.
An earlier start cannot follow that click on this recorder, subject
to direct paths and correct attribution. Keep it in the timing score
even though aligning to the extra click then uses future information.
Disclose the later-only score as a sensitivity. This is a retrospective
alignment test, not an online decision rule.

Predict onset 297.4121 ms after prefix end versus 124.1500 ms after
the actual extra mark. Compare absolute timing error in seconds on
identical cases. For the subset where the entering role has two earlier
starts in this REC during the 30 s before cue onset, also extrapolate
its last start interval once. No skipping, phase wrapping or refitting.
This deliberately gives the schedule model knowledge of who enters.
Break the link by rotating the extra intervals one place within each
date ordered by recording then cue time. Singletons rotate to themselves.

Seek an equal-date saving of at least 50 ms over the prefix, a gain
over rotation, and positive after each date deletion on >=10 cases
and >=3 dates. Separately require positive savings over own tempo on
>=10 common cases and >=3 dates. Report insufficient support otherwise.
A timing gain alone cannot prove hearing, transfer of a turn or intent.

## 3. Separate structural check

S04 (20 and 23 May 2018) and S05 (8 July 2023, all 17 segments kept
together) have no equivalent expert ornament flags. Use the same
length and prefix rule there, ignoring flag requirements on both
rows. Call it an extra mark, not an annotated ornament. Report both
contrasts separately from S01 and by day. Use the repository's #11
May file exclusions (27 pinned sheets, skip sw140b_Coda_27 and
sw143a_Coda_8 and any nonbinary role sheets). Group by file, role
column two, ordered times from column five. Match only within file.
Use Recording, SegmentWhale, TfS and positive gaps in S05. No
cross-tag credit assignment on these samples. Keep windows within
segments, with controls in the same segment. Roles may pool sources.

Run python3 -I experiments/ornament_clock.py S01.csv ornaments.p S04/ S05.csv --rows.
Use an independent recount. No new threshold or window search.
