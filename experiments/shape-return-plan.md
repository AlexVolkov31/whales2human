# T02 · When the two openings resemble each other, who starts next?

@AlexVolkov31 with OpenAI Codex, 20 December 2026. **Exploratory**, frozen
before constructing the outcome table. We have seen launch analyses,
overlapping PRs, S01 role and timing checks and #23's wearer waits.
No independent confirmation is possible on these reused recordings.

## Question and alternatives

If A's first four clicks resemble the last opening of tagged B, is B
more likely to make the next marked start? Common local rhythms, each
animal's pace, repeated turns and the fact that a whale cannot start
another call while still calling are rivals. Forecast the next marked
**role**, given a mark. No claim about silence, address or identity.
Compare #23 (continuous wait), #33 (a particular split opening), #35
(overlap artifact) and #15 (copying the number of clicks).

## Freeze the risk set

Use the pinned [S01](../SOURCES.md#s01-dominica-dialogues) CSV.
Follow the [development split](README.md#which-recordings-count) and
#23's fixed tags 106a, 114b, 119a, 061b, 078a, 085a and 090a. No spent
dates. Use full REC and the project's wearer convention B = role 1.
A is any other local role. Keep the published attribution independent
of timing similarity. Never count another view as another encounter.

- For each A onset find the latest earlier B onset within eight seconds.
  Require B finished by A, four marked clicks in each opening with three
  positive gaps, and no older call still ongoing at A. Never search back
  for a better match. Flag disputed wearer rows as in #23 (all gaps
  within 2 ms at equal length on a different same-day wearer tag).
- Forecast at A onset + 1 s. Require A's fourth mark by then, no other
  start through freeze and at least 100 ms since A's last mark visible
  by freeze. Veto competing marks within 10 ms of the two sets of four
  clicks, tied starts and disputed B. Segmentation and credit checks are
  offline filters. Never use A's eventual length as a feature.
- Score 1 if the very next marked start belongs to B, 0 if any other
  role. Require a positive wait up to eight seconds after freeze, within
  REC. Abstain on a disputed wearer target or a competing mark within
  10 ms of the new start. Report every loss, including early starts,
  missing and late marks. No target may be used twice.

## Test

For each opening divide each of its first three gaps by their sum to
get shares p. Similarity = 1 − sum(abs(pA − pB))/2. This ranges from
zero to one and ignores overall speed. Predict a positive coefficient.

Leave out a complete date. Fit logistic regression with an intercept
and L2 penalty (sum of log losses plus half the sum of squared slopes).
Use training means and population SDs only, scale constant columns by
one. Baseline inputs are both triples of shares, both opening spans,
time between B and A starts, whether B immediately preceded A, counts
of wearer and other starts in the eight seconds before A, A's visible
click count and time since last click at freeze. Add just similarity.
No other tuning. Predict all held-out rows and repeat for each date.

Primary gain = baseline minus augmented mean squared probability error
(Brier), averaged equally over dates. Require at least 60 scored events,
15 per outcome overall, five dates with both outcomes and at least two
dates with movable controls. Below this the evidence is inconclusive.
Seek gain >= 0.005, positive median slope, one-sided date sign reference
p <= 0.05 for improvement (omit ties), positive gain after removing the
largest date and refitting (earliest if tied), and lower augmented loss
than with wrong pairings. For that control rotate B's opening shares in
time order through every nonzero offset within held-out REC, recompute
only similarity, leave both separate opening features and labels fixed,
average over offsets per row then rows per date then dates. This isolates
the added term. Also check the direction after excluding A calls with
any annotated click after freeze and refitting. This last check uses
future boundaries deliberately, only as a diagnostic for self-overlap.
Failure on an adequately covered sample retires this prediction here.

Run `python3 -I experiments/shape_return.py "$D/S01/sperm-whale-dialogues.csv" --rows`
with NumPy. Include per-date results, misses and both probabilities.
Independently recover the rows and primary errors. Stop after these
checks. Further evidence requires new paired recordings and movement.
