# T01 · Does a whale signal an upcoming dive?

**Question.** When two animals are at similar stages of a surface interval, does one whale's fast five-click opening help predict the other one's departure?

[W02](../../discoveries/dive.md) tested the caller after it was already submerged. [F02](../failed/descent-command.md) shows why even a listener whose depth is nearly constant might already be turning. A useful next test needs observations before departure.

[F05](../failed/fast-listener.md) tested a shorter movement on the same development dates. The fast opening added no forecast benefit and both qualifying movements came from one date. The independent departure test remains open.

[Related test](../failed/listener-level.md) · Mean absolute error rose from 0.167 m to 0.458 m across ten windows. No wins and one tie. Failed for this size and horizon on three dates.

## Proposed test

- Find independently identifiable callers and listeners with synchronized clocks and movement records. Document the uncertainty in role and propagation time. Use an existing observational recording.
- At click five, compare openings under 500 ms with slower openings. Use a listener near the surface. Choose a measurable endpoint in advance, for example the onset of a sustained descent within 60 seconds that ultimately crosses 30 m. Fix the depth, duration, recovery and coverage rules before viewing the outcome.
- Make the first prediction from the listener's prior speed, pitch, depth, time near the surface and recent activity. Include the sender's motion and shared context where observable. Make a second prediction adding just the sound. Keep all dates and simultaneous recordings of one encounter together.
- Compare on unseen encounters using a specified score such as mean squared error of the predicted probabilities. Shift the cue within comparable behavior periods. Check for the same change *before* the cue and exclude movements already underway.

**What would change our minds?** If the acoustic model fails to improve on movement or the listener has started turning first, retain the simpler explanation. If it helps on independent encounters, show the unsuccessful cases and the strongest remaining common cause. A useful forecast would still leave intentional signaling open.

[Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
