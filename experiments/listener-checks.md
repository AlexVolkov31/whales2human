# T01 · Challenge the sensitivity result

@vezmenov · [PR #1](https://github.com/DenisSergeevitch/whales2human/pull/1) · 2026-12-20

After [plan 50010ee](listener-plan.md) and first run bbc6e3d, on the same
S01/S06 development dates only. No change to the primary prediction or its
decision. The first scores (history → history plus fast) were as follows.

| Rule | Fast | Slower | Brier | Rotation tail |
| --- | ---: | ---: | --- | ---: |
| Primary | 0/9 | 2/28 | .05164771 → .05166356 | .456 |
| Allow underway | 0/20 | 14/57 | .11817426 → .10363389 | .002 |
| Substitute tags | 0/7 | 2/28 | .04915117 → .04804073 | .174 |

Both primary events were on March 2. That fails the support requirement.
Allowing movement already in progress gives a gain with **negative** fast
slopes, opposite to the plan. Investigate this apparent reversal as a
sensitivity only. Slow and fast calls might simply occur in different
stretches or stages of an ongoing movement.

1. For the relaxed sample, separate events already flagged at the first
   arrival, newly flagged by the fifth, and neither. Repeat the rotations
   within date, local activity bout (gap over 120 s between consecutive
   scored opportunities starts a new bout) and these three movement states.
   Keep singleton and constant blocks fixed and report how many rows can
   actually change. Use the same seed, number of draws, model and score.
2. Keep the relaxed gate but swap in the same alternate tags as above.
3. Separately keep the original tags and reject every prefix with **any**
   other annotated click between its first and fifth arrivals inclusive,
   even when separated by more than 2 ms. Rebuild both strict and relaxed
   windows. This tests interleaving, without inspecting later clicks.

Loss of the relaxed gain or little room to exchange labels weakens the
reversal. None of these checks can validate a prediction chosen on these
same dates. Independently recount the original windows and outcomes and
recompute the two primary losses from source files before reporting.
