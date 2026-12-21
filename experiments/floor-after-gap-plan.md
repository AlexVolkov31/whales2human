# T03 · Does a long gap give the next start to the other side?

@AlexVolkov31 with OpenAI Codex. Exploratory challenge to
[#501](https://github.com/DenisSergeevitch/whales2human/pull/501).
The 15 pairs, +143 ms mean wait difference, 12 capped ties and the three
separating waits are already known. I have not scored intervening same-side
starts or recomputed the difference at a shared elapsed-time landmark.

Reuse exactly these S01 row pairs and one-based comparison clicks from
[the parent calculation](https://github.com/AlexVolkov31/whales2human/blob/4e4c73531a3a73c95ae1fdf3235ec7c705ea7ce1/experiments/closing_entry.py).
Rows include the header. No rematching or fitting.

```text
2 50 16
51 3 18
119 38 16
121 328 17
123 479 17
404 415 17
407 410 17
883 480 17
1075 1066 21
1688 1690 18
1760 1701 17
2208 2206 18
3213 3222 22
3215 3221 21
3233 3220 9
```

- At the comparison click, predict that a ≥100 ms W01 gap increases the
  chance that the *first* subsequent marked series in the REC starts on
  the opposite side within two seconds. Split role 1 from all other
  labels as in #501. Same-side re-entry or no further mark scores zero.
  A switch does not imply an acoustic reply. Exclude paired cases on
  ties or a disputed first successor (different tag that day, equal length,
  all gaps within 2 ms, or no unique S19A start within 10 ms, gaps within
  1 ms and matching count and wearer flag). Require a mark through the cap.
- Show all starts and capped waits, first allowing intervening series
  to reproduce #501 and then censoring a blocked switch at two seconds.
  Challenge with an equal clock 100 ms after the preceding click on both
  sides, keeping the earlier prediction's row selection. Report starts
  between the two landmarks and coverage losses. Treat the common clock
  as a timing diagnostic. A gap may not yet have ended at that time.
  Also count any change of numeric role and flag responses starting
  before the source's last mark. These checks cannot rescue the primary.
- Give each date equal weight. Compare alarm minus peer switch fractions
  with exact one-sided date sign flips and dropping the largest date.
  With fewer than ten pairs or three dates call it a coverage gap.
  Otherwise a nonpositive gain fails. A positive lead requires >10 points,
  p≤.05, survival of both clock and deletion checks, and fresh data before
  confirmation. Otherwise inconclusive. Audit the first marked successors
  separately from source rows. Run `python3 -I experiments/floor_after_gap.py S01.csv S19A.csv`.
