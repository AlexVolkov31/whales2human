# Who made a shared call? A conservative crosswalk for paired tags

@AlexVolkov31 with OpenAI Codex · 20 December 2026. **Exploratory
attribution audit**, not a behavior forecast. We saw the aggregate
conflicts and example triple in #21, the paired-tag screen in #14,
the ID join in #26 and the S01 analyses in #23 and #47. We inspected
headers, deployment counts and a sample for units. Freeze before joining
Assayag's reannotations. The primary question is whether a second table
gives a unique focal designation to disputed events. Numbering conventions
or inherited credit could explain an apparent contradiction.

Use the seven [S01 development dates](README.md#which-recordings-count)
and [Assayag et al.](https://doi.org/10.1080/09524622.2026.2684665),
retagged table at aab40e2. Other dates excluded. No learned forecast.
Use row numbers including headers. Keep all sensor views together.

1. Between different tags on a date, require at least four clicks,
   equal count and every gap within 1 ms. Ignore roles. Find the densest
   ±0.5 s window of start offsets centred on a candidate. Take its median
   as the alignment, require at least three links within ±0.5 s, unique
   on both sides. Compare with 20 false alignments at ±5,10,...,50 s.
   Reject a tag pair unless its count exceeds every displaced count.
   Veto competing same-clip marks within 10 ms of either onset. Mark
   components with more than two views separately. No forced pairings.
2. Join each view to the retagged file by tag, start within 10 ms,
   equal count and all gaps within 1 ms. Require mutual uniqueness and
   a defined Focal field. List the two S01 and retagged row numbers.
   Flag missing, conflicting, neither, both and unique credits.
3. Among clean two-view links with S01 label 1 twice, predict that
   over half will have exactly one retagged focal credit. Require 10
   opportunities overall, two dates and a majority after deleting the
   largest date (earliest on ties). Missing joins remain unresolved.
   Report counts by date and after deletion, and a 0.5 ms gap sensitivity.
   No inference of identity from a majority. A conservative candidate
   requires the same single credited side in both tables. No label swap.
4. Audit the history, cue and outcome rows used in #23 and #47 against
   both the crosswalk and same-tag reannotation disagreements. Use the
   two frozen --rows outputs from those PRs. Only count intersecting
   opportunities, never remove errors or relabel either forecast.

Run `python3 -I experiments/role_ledger.py S01.csv retagged.csv --rows`.
Independently recount the central conflicts and cross-check the join.
A same-source reannotation is not a second microphone or independent
ground truth. Require direct-path audio and deployment keys before
claiming an identified caller, recipient or echo.
