# T02 · Does a longer opening delay the next marked start?

**Exploratory, 2026-12-20.** Plan before extracting these returns. I have seen
the launch findings, including selected [W03](../discoveries/paired-starts.md)
timings, PR descriptions and S01 schema, role counts and input checks.
The development encounters are reused. Related PRs
[#3](https://github.com/DenisSergeevitch/whales2human/pull/3),
[#5](https://github.com/DenisSergeevitch/whales2human/pull/5),
[#6](https://github.com/DenisSergeevitch/whales2human/pull/6),
[#8](https://github.com/DenisSergeevitch/whales2human/pull/8) and
[#9](https://github.com/DenisSergeevitch/whales2human/pull/9)
study the returning call's internal timing. Here we score **when it starts**.
The sample overlaps. No independent replication is claimed.

## Observation and clock

Use the pinned [S01](../SOURCES.md#s01-dominica-dialogues) file and only the
[seven development dates](README.md#which-recordings-count). Preselect the
tag with most role-1 rows per date from the inventory (106a, 114b, 119a,
061b, 078a, 085a, 090a). Use the project's local wearer convention B = 1,
A = any other role. Group by full REC. Never join across clips or assume
a persistent partner. Use published assignments independently of synchrony.

Take the first A start strictly after each B start, before B starts again.
Never replace an unusable first cue. Require two prior B starts within
16 s of A, the latest within 8 s, and both calls finished by A's start.
Freeze at A + 400 ms, allowing time for a long first gap without shifting
the clock with the predictor. Require a positive first gap completed by
then and no further B start through freeze. Veto tied starts, competing
marks within 10 ms of either cue click or the returning onset, and disputed
wearer credits (equal length, every gap within 2 ms on another same-day
wearer tag). Treat full-call attribution checks as retrospective quality
filters. Report losses including starts already made, missing or late
returns. Do not skip to another return.

Target the time in seconds from freeze to B's next marked start, conditional
on a positive return within 8 s in that clip. No inference from silence.
A longer first gap predicts a longer wait. A competing explanation is B's
own clock and local activity. The tag time is an arrival time. Source
errors, shared movement and propagation remain possible.

## Frozen comparison

Leave one date out at a time. Predict seconds by ridge regression, with
intercept, training-only centering and population SD scaling, unit penalty
on standardized slopes, equal weight per training row, fitted waits clipped
to [0, 8]. Use B's last start interval, time from last B start to freeze,
last B first gap and duration, and counts of B and other starts in the 8 s
before A. Add only A's first gap. Compare absolute errors on the same rows.

Average the date means equally. Require at least 50 scored returns across
five dates, otherwise inconclusive. Seek a reduction of at least **50 ms**
(roughly the smallest W03 lead), positive median fitted cue slope and
one-sided exact date sign p <= .05 for better error, excluding ties.
Also require positive gain after dropping the largest date and refitting,
and lower error than the average over nonzero circular shifts of A's gaps
within held-out REC on the movable subset, keeping outcomes and baselines
fixed. Break largest-date ties by earliest date. Missing controls preclude
a positive result. Report date differences and the effect of removing
the largest group. A loss or subthreshold gain fails this rule on this
sample. No cutoff search. A new deployment with synchronized movement
and independent source checks would be needed to test transfer.

Run `python3 -I experiments/return_time.py "$D/S01/sperm-whale-dialogues.csv" --rows`
with NumPy. Print the flow, per-date errors, comparisons and every scored
row with source locators and both signed errors. Independently reconstruct
the scored triples and check the primary comparison.
