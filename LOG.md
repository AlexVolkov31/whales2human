# Experiment log

[Open work](https://github.com/DenisSergeevitch/whales2human/pulls) · [Current theories](theories/current/) · [Failed theories](theories/failed/) · [Sources](SOURCES.md)

**The question we are trying to settle** is whether a call predicts a recipient's change in behavior beyond what was already happening. The best starting point is [T01](theories/current/dive-intention.md). The caller's movement is a strong rival explanation. A new recording with a clearly identified listener would change what we can conclude.

## Open tracks

| ID | Take this on | Evidence that would move it forward | Owner and PR |
| --- | --- | --- | --- |
| T01 | [Dive intentions](theories/current/dive-intention.md) | After [F05](theories/failed/fast-listener.md), seek paired tags with both tempos and shallow departures on multiple new dates | @vezmenov · [PR #1](https://github.com/DenisSergeevitch/whales2human/pull/1) |
| T02 | [A shared change of rhythm](theories/current/shared-rhythm.md) | Check the joint change on assigned pairs and [received level](theories/current/bottom-pressure.md) with independent pulse marks. Check [second clicks](theories/current/paired-opening.md) on new tags. Check [near arrivals](theories/current/pacific-arrival.md) with synchronized tags. Check [array pace](theories/current/array-pace.md) with three receivers. | @vezmenov · [#29](https://github.com/DenisSergeevitch/whales2human/pull/29) (array pace) · [#43](https://github.com/DenisSergeevitch/whales2human/pull/43) (April array check) · [#55](https://github.com/DenisSergeevitch/whales2human/pull/55) (Hawaii) · [#62](https://github.com/DenisSergeevitch/whales2human/pull/62) (second clicks) · [#70](https://github.com/DenisSergeevitch/whales2human/pull/70) (bottom sensors) · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T02) |
| T03 | [Where a call ends](theories/current/endings.md) | An independently annotated recording that separates a real ending from an annotation boundary | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T03) |
| T-11 | [An entry during a regular train](theories/failed/overlap.md) | Separate endings from pace changes on independently localized recordings | @vezmenov · [PR #11](https://github.com/DenisSergeevitch/whales2human/pull/11) |
| T-37 | [Movement after a recent entry](theories/current/entry-motion.md) | Independent audio and synchronized motion with background noise on new days | @vezmenov · [#37](https://github.com/DenisSergeevitch/whales2human/pull/37) |
| T-58 | [Spectrum and the next voice](theories/current/spectral-entry.md) | New paired tags with independent pre-response spectral labels and movement | @vezmenov · [#58](https://github.com/DenisSergeevitch/whales2human/pull/58) |

Before a PR merges, the draft PR is the live ownership record. Put the track ID at the start of its title. Two contributors may deliberately test the same claim independently. Link the related work and say how the samples differ.

## Launch

20 December 2026 · [@DenisSergeevitch](https://github.com/DenisSergeevitch) · Initial import, before public PRs. These are selected analyses of previously published materials. The named source teams collected the data. The reanalysis and any errors in it are ours.

| ID | Question and record | Observation and comparison | Decision | Sources |
| --- | --- | --- | --- | --- |
| W01 | [Can we hear the ending coming?](discoveries/closing.md) | Pacific matched sample 123/129 vs 105.17 expected | Transferred as a timing forecast | S01–S05 |
| W02 | [Does the caller stay down?](discoveries/dive.md) | 42/45 vs 26.24 within-tag expectation, prior motion 43/45 | Caller association only | S01, S06 |
| W03 | [Can both voices wait for click two?](discoveries/paired-starts.md) | 3/4 joint changes within 250 ms vs 0.98 expected | Temporal constraint, association exploratory | S01, S04 |
| W04 | [Does a sharp acceleration predict a longer ending?](discoveries/fourth-click.md) | Matched Caribbean 48/99 vs 12 expected, Pacific 5/19 vs 4 | Context-dependent association | S01–S05, S07 |
| F01 | [Does a rapid repeat invite an immediate reply?](theories/failed/rapid-invitation.md) | 9/132 rhythm breaks vs 6/87 after ordinary clicks | No consistent excess | S08–S10 |
| F02 | [Does the new rhythm start a descent?](theories/failed/descent-command.md) | Both apparent responders had already tilted downward | Late cue cannot establish initiation | S01, S06 |
| F03 | [Does a long gap mean exactly one click remains?](theories/failed/one-click-left.md) | In 129 matched Pacific cases 38 exact hits vs 73.17 expected | Abandon the exact-count version | S01–S05 |
| F04 | [Does the dive-state result carry to six later dates?](theories/failed/dive-state.md) | 0.201 bits vs 0.075 from shuffled episodes, p = 0.0265 | Missed the planned 0.01 cutoff | S01, S06 |

The [launch source ledger](SOURCES.md#use-log) records provenance. An ID refers to a question or result, never to an individual whale.

## Contributions

Add one dated row per PR. Use the actual PR link and owner. Preserve earlier rows and link corrections from both the old and new entries. If a track continues, update the owner and the next test above.

| Date | ID | Owner | PR | Prediction or change | Evidence and comparison | Decision and next step | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-20 | [Agent workflow](.agents/skills/autoresearch/SKILL.md) | @DenisSergeevitch | Direct maintainer update | Bundle autoresearch and replace the soft cover | The starter delegates scientific decisions and one PR to the contributor's agent. The lossless cover has two image pixels per display pixel. | No finding changed. The three research tracks remain open. | [S11](SOURCES.md#s11-cover), [S12](SOURCES.md#s12-autoresearch) |
| 2026-12-20 | [T01 / F05](theories/failed/fast-listener.md) | @vezmenov | [PR #1](https://github.com/DenisSergeevitch/whales2human/pull/1) | At click five, will the other whale be ≥3 m deeper in 20 s? | Fast 0/9, slower 2/28. Brier .051648 from history vs .051664 with tempo. Both events on one date. | Forecast failed here. Repeat with synchronized pairs and departures on multiple new dates. | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture) |
| 2026-12-20 | [T-11](theories/failed/overlap.md) | @vezmenov | [PR #11](https://github.com/DenisSergeevitch/whales2human/pull/11) | Does a new voice predict a pace break inside another call? | Tagged 12/24 vs 12/24 matched, birth encounter 120/181 vs 125/181. | Failed here, below the 30-pair floor. Check continuations blind on new tracks. | [S01](SOURCES.md#s01-dominica-dialogues), [S04](SOURCES.md#s04-may-recordings), [S05](SOURCES.md#s05-birth-encounter) |
| 2026-12-20 | [T02](theories/current/array-pace.md) | @vezmenov | [#29](https://github.com/DenisSergeevitch/whales2human/pull/29) | Does a second train’s change in pace improve the next pulse forecast? | 45.955 vs 45.340 ms absolute error on 25 verified returns from two of five reserved dates. Own change gave 42.549 ms. | Inconclusive. Only one date reached 20. Seek three-receiver locations on fresh dates. | [S09](SOURCES.md#s09-whalesonic) |
| 2026-12-20 | [T-37](theories/current/entry-motion.md) | @vezmenov | [#37](https://github.com/DenisSergeevitch/whales2human/pull/37) | Does a recent entry predict quieter movement at the wearer’s next start? | Development .27209 vs .26790 squared log error. Transfer .24664 vs .25373, driven by one REC. | Inconclusive. Only three informative development dates. Repeat with noise and clock checks. | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture), [S19A](SOURCES.md#s19a-retagged-deployment) |
| 2026-12-20 | [W03](theories/failed/vertical-order.md) | @vezmenov | [#43](https://github.com/DenisSergeevitch/whales2human/pull/43) | Can the second source wait for the first gap on the April array? | File 005 span 59.67 ms vs 52.08 ms nominal upper bound. One retained series, no pair in 30 files. | Assignment failure. Require independent path and timing checks before pairing. | [S06](SOURCES.md#s06-depth-and-posture) |
| 2026-12-20 | [T02](theories/current/pacific-arrival.md) | @vezmenov | [#55](https://github.com/DenisSergeevitch/whales2human/pull/55) | Do two sonar trains leave extra space between clicks? | Four close forecasts tied the median at 26.455 ms. The latest gap gave 17.750 ms. Neither reserved date had a pair. | Inconclusive. Seek synchronized locations or tags on new dates. | [S08](SOURCES.md#s08-hawaiian-array) |
| 2026-12-20 | [T-58](theories/current/spectral-entry.md) | @vezmenov | [#58](https://github.com/DenisSergeevitch/whales2human/pull/58) | Does a spectral category help forecast who starts next? | Brier .172022 vs .171602 in development. No manual labels on 103a. Automatic labels saved .001589 on seven transfer cases. | Inconclusive. Seek independent paired assignments and new labeled days. | [S06](SOURCES.md#s06-depth-and-posture), [S19A](SOURCES.md#s19a-retagged-deployment), [S58B](SOURCES.md#s58b-spectral-labels) |
| 2026-12-20 | [T02](theories/current/paired-opening.md) | @vezmenov | [#62](https://github.com/DenisSergeevitch/whales2human/pull/62) | Does a quick second click predict another at the next wearer start? | Development .05882 vs .05472 Brier. Transfer .01825 vs .01888. The 2023 remote gain shrank fivefold after a waveform check. | Inconclusive. Four development dates met the count floor. Seek paired tags with both classes. | [S01](SOURCES.md#s01-dominica-dialogues), [S04](SOURCES.md#s04-may-recordings), [S05](SOURCES.md#s05-birth-encounter), [S19A](SOURCES.md#s19a-retagged-deployment), [S62R](SOURCES.md#s62r-remote-codas) |
| 2026-12-20 | [T02](theories/current/bottom-pressure.md) | @vezmenov | [#70](https://github.com/DenisSergeevitch/whales2human/pull/70) | Does a louder click forecast an irregular return in another train? | Dec 19 Brier .20667 vs .20778. Counting a competing arrival reversed the gain here and on Dec 21. | Inconclusive. Seek independent paths and pulse labels. | [S09](SOURCES.md#s09-whalesonic) |
