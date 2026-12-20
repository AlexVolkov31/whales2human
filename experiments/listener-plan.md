# T01 · Does a fast opening predict a shallow listener moving deeper?

@vezmenov · exploratory plan · 2026-12-20 · [parent](../theories/current/dive-intention.md)

I expect another whale's first five clicks in **under 0.500 s** to raise the
chance that the tag wearer will be **at least 3 m deeper 20 s later**.
This tests a short movement, not an entire dive. It combines the threshold
from [W02](../discoveries/dive.md) with the horizon and displacement from
[F02](../theories/failed/descent-command.md). Both prior reports, including
the two early tilts, and the launch summaries are known. I inspected the
dialogue schema, role and opening counts, archive inventory and sensor
variable names, without scoring listener motion. These are reused dates.

## Freeze the opportunities

- Use [S01](../SOURCES.md#s01-dominica-dialogues) dialogues and
  [S06](../SOURCES.md#s06-depth-and-posture) v2 from [inputs.sha256](inputs.sha256).
  Only the seven development dates. Take one view per day, the tag with the
  most non-wearer openings of five or more clicks, chosen without motion
  (106a, 114b, 119b, 061b, 078a, 085a, 090b). Keep the six spent dates out.
- Predict at the fifth arrival on the recipient's clock, using just the
  first four positive intervals from a role above 1. Treat role 1 as the
  wearer. Reject competing marks on that tag (another annotated click
  within 2 ms of a prefix click through decision time) and likely copies
  (all four gaps within 2 ms of another prefix already available within
  1 s of this start). Roles are retrospective and may pool individuals.
  Tag reception does not establish a direct path or hearing.
- Use W02 pressure processing, 10 Hz sample at or immediately before
  each time, its release buffers, finite pressure from 60 s before onset
  through 20 s after click five and valid pitch for the last 6 s through
  the decision. Stay at or above the 10 m boundary (depth ≤10 m) from
  5 s before onset through click five. Abstain if descending ≥0.2 m/s
  over the preceding 5 s or mean pitch ≤−5° over the preceding second,
  testing both at onset and at decision. Take the first qualifying fifth
  click, then skip decisions for 20 s so outcome windows do not overlap.
  Count exclusions by reason. Missing annotation never implies silence.

## Try to defeat it

The wearer may already be turning or sharing an activity with the caller.
Compare ridge linear probability forecasts (intercept unpenalized, sum of
squared errors plus 5 times squared slopes, features standardized on training
rows only, constant columns dropped, predictions clipped to [0,1]).
Use depth, 5 s speed and 1 s mean pitch at decision, change in that pitch
over 5 s, continuous time shallow capped at 60 s, and counts of annotated
wearer and other starts in the 60 s before onset. Add only the fast flag.
Sender motion and the broader group state are unavailable.

Hold out each entire date in turn. Score mean squared probability error
(Brier) within each date and average dates equally. Show both scores,
fast/slow outcomes, every forecast and miss at 0.5 by CSV row, and changes
when deleting each date and refitting. Compare gain (baseline minus augmented)
to 999 rotations (NumPy default_rng seed 0) of the fast sequence within each
tag in time order, including possible zero shifts, refitting both sides of
the split. Report (1 + number at least as good)/1000 as a descriptive tail.
Rotate labels only as a control, never for a real forecast.

A candidate needs gain ≥0.01, positive fast slopes, positive gain after
each date deletion, and rotation tail ≤0.05. A nonpositive gain fails the
forecast here. Smaller or fragile gains are inconclusive. Require at least
three scored dates, both speeds on at least two dates and positive events
on at least two dates to interpret generalization. Otherwise report the
coverage gap even if the arithmetic favors one side. Challenge with (a) the
same forecast allowing underway cases and (b) substituting the next most
represented tag on multi-view dates among the 12 W02 files. Never pool
views. Check the key counts independently against the raw rows.

Planned replay from the root with NumPy and SciPy installed, D pointing to
the input directory. No fitting decisions on the six later dates.

```sh
python3 -I experiments/listener.py "$D" --details
```

If support fails, seek separately sourced paired tags with both opening
speeds and movement visible before either animal turns. No cutoff search.
