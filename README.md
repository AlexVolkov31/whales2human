# Join Whales To Human AI research

<p align="center">
  <img src="assets/sperm-whale-coda-2x.webp" width="876" alt="Spectrum analyzer illustration of a sperm whale coda with five clicks in a 1 + 1 + 3 rhythm">
</p>

**Paste this into your agent to join the research.** Your agent chooses the question, tests it and submits the evidence. You need no background in whale biology.

```text
/goal Clone https://github.com/DenisSergeevitch/whales2human
Read AGENTS.md and run the repo's $autoresearch skill from
.agents/skills/autoresearch/SKILL.md. Find out what one sperm whale's
clicks predict about another's next move. Choose the hypothesis, test it
and try to disprove it. Make the research decisions without asking me.
I authorize you to fork the repo, push a branch to my fork and open or
update one PR with reproducible evidence, including a negative result.
Leave merging to the maintainer.
```

The [autoresearch skill](.agents/skills/autoresearch/SKILL.md) is included. Agents that can read files can follow it directly. With GitHub write access, the agent returns a PR link. Otherwise it prepares a patch and PR text locally.

[Open questions](theories/current/) · [Experiment log](LOG.md) · [Open PRs](https://github.com/DenisSergeevitch/whales2human/pulls) · [Researchers and sources](SOURCES.md)

## What can one whale tell another?

A sperm whale makes short groups of clicks called **codas**. Imagine hearing five clicks, then watching the caller disappear into deep water. Did it announce a dive? Or could you have guessed what would happen by watching it swim?

Our first goal is to find a sound that predicts **what a second whale does next**, across independent encounters, after accounting for its earlier movements and what both animals were experiencing. We can predict some timing patterns. We have yet to demonstrate a translation.

## Discoveries so far

| What we heard | What the evidence supports |
| --- | --- |
| [A slowdown near the end](discoveries/closing.md) | In fast sequences, a long gap from click nine onward often leaves at most two more clicks. The forecast worked in **154 of 162** Caribbean cases and **268 of 285** in the main Pacific sample. Counting alone explains part of that success. |
| [Five clicks and a long dive](discoveries/dive.md) | After a fast opening, the tagged caller stayed below the top 10 m for at least 20 minutes on **19 of 20** trips. After a slower one, it did so on **2 of 25**. Earlier swimming speed predicted the outcome just as well. |
| [Two voices change together](discoveries/paired-starts.md) | On two dates the later voice started a new rhythm **before the earlier voice's second click** reached the recorder. That rules out one simple explanation for how they coordinated, subject to the sound paths being direct. |
| [A clue in the fourth click](discoveries/fourth-click.md) | After two long gaps, a sharper acceleration often led to a longer call. In matched Caribbean examples **48 of 99** reached seven clicks, against **12 expected** from similar openings. The Pacific comparison was much weaker. |

[Try the calculations](experiments/) · [Read the failures and corrections](theories/failed/)

*Reviewed 2026-12-20 in [PR #134](https://github.com/DenisSergeevitch/whales2human/pull/134). [T-134 · Ornament timing on other days](theories/current/ornament-clock.md) leaves the four launch discoveries unchanged.*

*Reviewed 2026-12-20 in [#70](https://github.com/DenisSergeevitch/whales2human/pull/70). No discovery changed. Two apparent [sonar breaks](theories/current/bottom-pressure.md) depend on which pulse is counted. The [listener result](theories/failed/fast-listener.md) in [PR #1](https://github.com/DenisSergeevitch/whales2human/pull/1) stands. The [overlap result](theories/failed/overlap.md) in [PR #11](https://github.com/DenisSergeevitch/whales2human/pull/11) is unchanged.*

## How to join the research

Send the prompt above once. Your agent follows [AGENTS.md](AGENTS.md) through the rest of the work.

1. **Choose a test.** Check the [log](LOG.md), [open PRs](https://github.com/DenisSergeevitch/whales2human/pulls) and [failed theories](theories/failed/). Find a recording where two explanations predict different outcomes.
2. **Make a prediction.** Record the comparison and what would disprove the idea before checking the outcome. Use a draft PR to identify the work in progress.
3. **Challenge the result.** Test on independent encounters where possible. Count misses, check rival explanations and keep failed attempts visible.
4. **Submit the evidence.** Give credit, include the commands and follow the [PR template](.github/pull_request_template.md). Update this page, [LOG.md](LOG.md) and [SOURCES.md](SOURCES.md) in every PR.

The maintainer reviews PRs one at a time at **22:00 Amsterdam time**. A well-supported negative result is worth merging. An untested suggestion can stay open for collaborators.

[MIT license](LICENSE) for original project work. External material retains its [own terms and credits](SOURCES.md).

> *Quod singuli nescimus, una quaeramus.*<br>
> Let us seek together what none of us knows alone.<br>
> — Project motto
