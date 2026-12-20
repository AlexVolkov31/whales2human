# W04 · Does the fourth-click advantage travel across clans and speakers?

@AlexVolkov31 with OpenAI Codex · 20 December 2026. **Exploratory.** We
know W04's pooled counts, #25's ungated ratio test, #28's new Caribbean
recordings, #46's W01 clan comparison, #39's turning result and the #63
audio proposal. We have seen the S01 development records in #23 and #47.
Freeze before per-clan W04 scoring or constructing the recipient table.

## Within-call test

Use [S02](../SOURCES.md#s02-pacific-codas) version 2. Keep the
[original gates](../discoveries/fourth-click.md) unchanged. At click four
gaps 1 and 2 must each be at least 220 ms, gap 3 from 15 to below 160 ms.
Sharp means three times gap 3 is less than the mean of the first two.
Predict seven or more marked clicks. Use the positive interval sequence,
not the archive duration field. Reproduce the date-only matching first.
Then require the same vocal clan as well as the same date. Keep the three
nearest mild openings under W04's 1.15 limit on each first gap and summed
squared log-distance ranking, original row order on ties.

Report all clans including abstentions. For each sharp case compare
the actual binary outcome to the fraction among its peers. Average
differences within date then across dates. Require at least five matched
cases on three dates per scorable clan. A shared advantage requires
two scorable clans, at least +0.10 per clan, still positive after dropping
its largest matched date, earliest on ties. Otherwise record failure
or insufficient coverage. Rotate whole seven-click outcomes by every
cyclic offset within date and clan among eligible openings as a reference.
Account for repeated peers. Compare with the known Caribbean result
without pooling populations or calling these new recordings.

## Does another voice enter differently?

On [S01](../SOURCES.md#s01-dominica-dialogues) development tags 106a,
114b, 119a, 061b, 078a, 085a, 090a only, forecast from click four of
a non-wearer call. Require a completed wearer call starting in the
preceding eight seconds, no other ongoing call at onset, no intervening
start through click four and no competing marks within 10 ms of the
opening clicks. Screen ambiguous wearer credits as in #47. Reject ties,
crowded target starts and mixed credits. Predict a *later* next marked
wearer start following a sharp opening, conditional on a return within
eight seconds from click four in the same REC. Keep the first eligible
forecast per target. For each sharp trial select up to three mild trials
on the same tag within a factor of two for time since last wearer onset
at freeze and with W04-matched initial gaps. Compare waits in seconds.
Match the wearer's prior timing and local activity by requiring the same
number of wearer starts in the preceding eight seconds (one vs multiple).
Report misses, controls, dates and leave-largest-date change. Require
ten matched cases across three dates, a mean date advantage of at least
0.1 s and a positive direction after date deletion. Otherwise inconclusive
for low support or failed for small gains. Missing labels never imply
silence. No inference of hearing or meaning.

Run `python3 -I experiments/clan_four.py pacific.csv dialogues.csv --rows`.
Independently reconstruct matched counts and outcome sums. Keep all
negative outcomes and do not change the rule to rescue sparse clans.
