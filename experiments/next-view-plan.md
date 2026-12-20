# Do two records of one series agree on the next annotated start?

@AlexVolkov31 with OpenAI Codex · 20 December 2026 · Exploratory.
Use S01 development rows and the pinned #66 row ledger. From that
earlier audit we know 251 links, 97 consistent single sides and 86
of those with a later mark at least two seconds out in both RECs.
No next-series comparisons yet. Unlike #81 this concerns the next
annotation, including disagreement, without preselecting a matched
successor. Shared annotation and crowding are strong alternatives.

Use all single-side anchors as primary. Repeat on all 251 as a
nested diagnostic only. Require a mark at or beyond +2 s on both
tags in the same respective REC to reduce boundary effects. This
is a retrospective audit. At each anchor start compare the very
next start on each side in (0,2] seconds. Exclude onset ties to
10 ms (anchor or competing next start). Neither side marked means
abstain. One side marked means disagree. For two marks require onset
delays within 50 ms, equal count and every corresponding gap within
2 ms. This is an operational definition of concordance. Report
timing alone, a relaxed 100 ms and 5 ms screen, and any mismatch
where the earlier successor has a different intervening series on
the other record before a match to the later successor. No joining
the outcome through the anchor ledger. Check the latter by searching
the earlier side forward within the same two seconds for the later
side's first successor. Count a skip candidate only for a unique match
and initial delay difference over 50 ms.

Report row locators, abstentions, dates, equal-date mean, range after
dropping each date, and a decoy rotating right outcomes one position
within tag pair in left time order among scored anchors. Empty versus
empty in this decoy earns no credit. Seek >=90% strict agreement on
average and on each deletion, above the decoy, with at least 30
opportunities over 3 dates. Otherwise fail or mark thin coverage.
Check the consistent-side sample after excluding all anchors flagged
as double wearer under the broader #23 gap-only rule. No inferred
absence, reception, path, reply or assignment of the next signal.

Run `python3 -I experiments/next_view.py S01.csv pairs.csv --rows`.
Recount key results with separate code. Use no spent S01 dates.
