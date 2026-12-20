# Does a tagged voice repeat its pattern after another onset overlaps it?

@AlexVolkov31 with OpenAI Codex · 20 December 2026 · Exploratory.
We have seen S01 in #23/#47/#66 and the overlap caveat in #35. A coarse
screen of adjacent starts within half a second of the annotated end
found 78 overlaps and 47 later entries. No return shapes were compared.
A competing explanation is repetition already underway in a bout.

Use S01 development tags 106a,114b,119a,061b,078a,085a,090a. Within REC
sort by start then CSV row. A is role 1 with at least four clicks, B the
immediately following different role. B must start strictly after A
starts and within 500 ms either side of A's last mark (sum of gaps).
An earlier B than that last mark is overlap. Freeze at the later of
that last mark and B onset. Predict whether the first subsequent
role-1 series C repeats A, conditional on its start within eight seconds
of freeze. Reject a wearer return already underway. Require a previous
wearer P starting in the ten seconds before A and ending before A.
Reject another active series at A, any of these four starts within
10 ms of another row's click or any disputed role-1 credit per #23
(equal counts and every gap under 2 ms apart across tags on a date).
No skipped returns or second view. These are local marks only.

Repeat means equal click count and each corresponding gap within a
factor of 1.15. Measure repeat of P by A as a history control. Compare
overlap to later entry, on the same tag, equal A count and previous
repeat bit, A spans within factor 1.25. In time order greedily pair
without reuse, minimizing absolute log span ratio plus difference of
absolute distances to the end in seconds, then control row. Report raw
rates, losses, row quadruples, date differences, equal-date mean and
range after dropping any date. As a temporal control rotate whole C
patterns one place forward within date among all eligible returns
before rescoring fixed pairs. Require 10 pairs on 3 dates, 3 matched
repeats and +10 percentage points above zero, above rotation and still
positive on each deletion. Otherwise fail or report thin coverage.
Check direction after removing overlaps with another onset between B
and C. No auditory, repair or identity inference.

Run `python3 -I experiments/overlap_return.py S01.csv --rows`.
Recount key results with separate code. Use no spent S01 dates.
