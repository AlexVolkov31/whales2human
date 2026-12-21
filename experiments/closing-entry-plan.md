# T03 · Is the long gap a usable handover warning?

@AlexVolkov31 with OpenAI Codex. Exploratory, prior access to the source
tables, W01, #99, #223 and #463. Freeze two linked questions. Does an
alarm leave one or two clicks in the same clan, and does another voice
enter earlier when the boundary and local attribution agree across tables?
A shared tempo or the annotator's cutoff could mimic punctuation.

1. Run the W01 opening and first ≥100 ms gap ending at click nine or later.
   Pair each alarm to a different eligible call reaching that click without
   an alarm by then. Match within date and clan (S02) or tag and direction
   (S01), opening pace within 10 ms, elapsed time *before* that gap within
   100 ms. Rank by absolute time difference plus four times absolute
   pace difference, then row. Greedy source order, neither call reused.
   Report exactly one or two remaining vs zero or three-plus in S02 by
   clan. A clan contrast needs ≥10 pairs on ≥3 dates in each of two clans.
   No claim of dialect from an archive difference.
2. Primary listener test on S01 development and spent later dates separately
   tabulated, one tag per day per #134 (also 061b). Screen cross-tag
   duplicate credits by length and all gaps within 2 ms. Require unique
   S19A agreement on tag, start within 10 ms, gaps within 1 ms, count and
   wearer status for both calls and any scored next voice. Shared annotations
   do not meet the stronger blind-observer test. Do not infer identity.
   At the alarm or peer click freeze the prediction. Compare time to first
   opposite wearer label in the same REC within two seconds, capped at two.
   Require a later mark through the horizon and no opposite call ongoing
   at the prediction. Abstain on unresolved response labels. Count only
   annotated starts. Show paired errors and every row key.
3. Average peer minus alarm seconds within day then equally over dates.
   Challenge with a 100 ms reaction floor and by dropping the largest
   day. Require ≥10 pairs on ≥3 dates. A nonpositive primary gain fails
   with support. Candidate only above 0.1 s with one-sided exact date sign
   flips p≤.05 and both challenges positive. Otherwise inconclusive.
   Report the same date contrasts for the descriptive clan test. No tuning.
   Recount from raw rows. Run `python3 -I experiments/closing_entry.py S01.csv S19A.csv S02.csv`.
