# Does matching the first three gaps predict the continuation on other dates?

@AlexVolkov31 with OpenAI Codex · 20 December 2026 · Exploratory.
We know W04 and #67, #86 and #84 including aggregate results and
have used these archives before. No continuation scores for these
rules have been computed. Test recurrence without reading full-call
type labels. Alternatives include ordinary tempo, repertoire, recorder
selection and segmentation. This is a within-series forecast only.

At click four predict the exact total number of clicks AND, if there
is a fifth click, its gap within a factor of 1.15. A correct stop at
four earns one hit. Use consecutive positive gaps, stopping at the
first missing or nonpositive value. Require three. Inputs are the first
three gaps only plus archive and Pacific clan for grouping. Keep one
S01 view per development day as in #67. Hold out each whole date.
Separately hold out entire calendar years in S02 v2, matching only
within named clan. Exclude unassigned labels. No transfer across oceans.
Compare within the same W04 class (out of gate, sharp or mild), using
the original thresholds. Require at least 11 training calls in class.
Exclude all training rows with the identical three-gap prefix to
guard against exact copies. Break ties by CSV order.

Compare 11 nearest by sum of squared log ratios of the three gaps
to 11 nearest by absolute difference in log span through click four.
In both, predict the modal total count (smaller on ties) and median
fourth gap among peers with that predicted count if >4. For a decoy
keep the shape neighbors but rotate training continuations one place
within their training pool in CSV order before the vote. Record all
predictions and misses, coverage, count-only and joint hit rates,
joint score among cases that continue and equal-date or equal-year
joint gain with every single-group deletion. Success per archive needs
>=100 cases over >=5 held-out groups, mean joint gain >=5 percentage
points, above decoy, positive on every deletion and on continuing
cases overall. Otherwise fail or mark insufficient coverage. Only
claim transfer of the advantage if both pass. No inference of a word,
speaker, reply, syntax or semantic content.

Run `python3 -I experiments/early_template.py S01.csv S02.csv --rows`.
Recount key results with separate code. Use no spent S01 dates.
