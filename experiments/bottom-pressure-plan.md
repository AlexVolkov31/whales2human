# Does an abrupt rise in received level predict another train losing pace?

[F01](../theories/failed/rapid-invitation.md) · [T02](../theories/current/shared-rhythm.md) · @vezmenov · 2026-12-20

Suppose two sustained sonar trains are present. A stronger click
from A could accompany a change in direction or activity that also
predicts B's next interval becoming irregular. The rival is ordinary
variation in B or shared detectability. A turn of the receiver beam,
prey, ambient noise or a missed pulse could create the pattern.
These are levels measured by bottom instruments. They cannot tell
us what reached a whale.

## Before looking at samples

Use [WhaleSonic S09](../SOURCES.md#s09-whalesonic), synchronized
bottom FLACs. The buoy recording overview mentions sperm whales
during these windows, including multiple animals on December 29.
Other cetaceans are also present. The overview guides sampling,
never species assignment. Prior access to metadata and file hashes,
sensor layout, timing documentation and earlier buoy results. No
pulse screening or forecasts on these dates. Separate dates from
[#29](https://github.com/DenisSergeevitch/whales2human/pull/29) and
the dated F01 case. Unspecified F01 windows could overlap. See also
[#68](https://github.com/DenisSergeevitch/whales2human/pull/68) on
arrival order. Here the cue is **level**, with the same instruments
fixed on the bottom.

One selected excerpt per date, UTC file start and elapsed seconds.
All views on a date stay together. Do not select by scoring success.

| Date | File | Seconds | Use |
| --- | --- | ---: | --- |
| 2023 Dec 29 | 17:20 | 0–600 | Development |
| 2023 Dec 18 | 23:50 | 240–600 | Transfer |
| 2023 Dec 19 | 22:00 | 300–600 | Transfer |
| 2023 Dec 22 | 10:10 | 300–600 | Transfer |
| 2024 Jan 4 | 17:30 | 180–600 | Transfer |

## Forecast and rivals

- On December 29 choose and fix **one** of the two triangular
  clusters (A or B) for all dates based on pulse visibility and
  checkable delays. Establish tracks by two independent delays
  within that cluster, without the A–B timing comparison. Use
  physical bounds allowing for clock uncertainty. Screen broadly
  matched shifts and ambiguous paths. Document detector settings
  and coverage before forecast errors.
- At B plus 250 ms on the reference instrument, B must have a
  history of at least four pulses with its last three gaps in
  0.35–1.5 s, each within 15% of their median. Use A's latest
  distinct pulse in the interval from B's preceding pulse to B,
  given three earlier A pulses and regular A history. Use the
  most recent if several A tracks qualify. Allow for the travel
  delay across the cluster before making the forecast. One forecast
  per B pulse. Require the A cue to precede the B outcome at all
  three receivers.
- Predict a break, defined as a next B interval differing by >10%
  from B's median, conditional on a verified first same-path return
  after the decision within two seconds. Exclude ambiguous track
  assignments, missing follow-up and returns already underway.
  Do not count nondetection as a pause. A rises if at least two
  of three sensors show ≥6 dB higher pulse RMS than that sensor's
  median over A's preceding three pulses. Predict more breaks after
  a rise. Compare a fixed +.10 probability adjustment for a rise
  to leaving the forecast alone, cap at 1. Use B's own +.10 after
  a B rise as a rival. Score Brier on all eligible forecasts and
  show counts conditional on rises.
- Fix the baseline before scores. Include B's recent irregularity,
  activity and local noise or detectability. If learning is needed,
  fit only on December 29 and never on transfer. Compare one-pulse
  earlier A rises and rotate A's indicators within time blocks with
  rhythm and outcomes fixed (999 rotations, seed 68, add one).
  Report leave-one-date-out transfer means, equal date weights,
  missing returns, individual misses and repeated trains. Separately
  require agreement on all three sensors and rule out doubled
  intervals as possible missed pulses.
- Require at least 20 returns on three transfer dates and at least
  15 rises overall on transfer. Seek ≥.002 mean Brier saving there,
  >0 after dropping any date, better than B's own adjustment and
  earlier A, tail ≤.05 and positive under both challenges. A
  nonpositive saving with adequate support fails. Other misses or
  unresolved attribution are inconclusive. An apparent gain that
  only predicts missed pulses cannot establish a behavioral change.

Check key counts and errors independently. Keep recordings, coordinates
and sensor metadata outside the repository. Replay in Python with
NumPy, SciPy and SoundFile. A decisive follow-up would require
verified source positions and independent monitoring of B's returns.

```sh
python3 -I experiments/bottom_pressure.py "$D" --details
```

## Pulse audit before forecasting

[#70](https://github.com/DenisSergeevitch/whales2human/pull/70).
On December 29 the first 90 s at five times background yielded
124, 96, 79 peaks in triangle A vs 0, 1, 1 in triangle B (20 ms
minimum spacing). On A the first two minutes had repeated offsets
around 100/121 ms and 178 ms relative to A1. Some peaks appeared
20–30 ms after a louder one. The last two minutes also had repeated
64 ms offsets. Only signal quality, delay counts and examples of
single arrivals inspected, no paired forecast or transfer screening.

- Use A1 as reference with A2 and A3. Each selected excerpt starts
  fresh. Filter 4–20 kHz causally, order four, retain every fourth
  sample at 50 kHz. Use 0.5 ms RMS maxima over ±25 ms to suppress
  repeated lobes. Require ≥2.8 times the trailing one-second median
  updated every 0.1 s. Ignore the first 1.1 s and final 0.1 s
  for peak detection. Use 221, 200, 207 ms as pairwise limits
  (nominal 281, 251, 261 m sides divided by 1,400 m/s plus ~20 ms
  for clock and geometry uncertainty). The longest search including
  peak confirmation fits by 250 ms.
- Keep triple matches as tentative paths, with both offsets within
  3 ms of the last pair on a path, age ≤2 s. Require unambiguous
  matching to extend. Retire competing paths. Prefer the longest
  matching history if alternate triples share peaks and reject ties
  between established paths. No matching to the predicted return
  time. Separate paths by ≥12 ms on at least one offset throughout
  their last four pulses. Require distinct peaks on all three
  sensors across histories. Reject three historical reference
  pulses consistent with a fixed delay within 8 ms. Require
  distinct first same-path returns, reporting lost tracks, search
  edges and early events.
- Use only observed history at the decision. End forecasts 2.5 s
  before the excerpt ends. The fixed baseline is .10 plus .10 for
  any last-three deviation >5%, .10 for a last B peak under 5×
  background on any receiver, .10 when ≥6 other reference peaks
  appear in the preceding 2 s. These bounds are assumptions.
  Report B and one-step-back A adjustments separately (no rise
  if the older window is unavailable), and compare score against
  a constant empirical development break rate if there are scores.
  Use chronological rotations within reference-minute blocks and
  report how many blocks have both values. For the all-three
  challenge keep the same cases but require all three increases.
  In the missed-click check exclude returns at 1.8–2.2 periods.
  Keep date-level means undefined when no returns are verified.

## Before the first score

For one reference maximum, keep all geometrically permitted triples
until a repeat resolves the ambiguity. Assign one unique longest
matched history, retire tied competitors and forbid reuse of its
matched peaks. Unresolved tracks expire after two seconds. A tie
or loss of the path ends eligibility for follow-up and counts as
missing. Require at least four A pulses to evaluate a rise and five
to look one pulse earlier. Use the same A and B regularity criteria.
Compare the first verified return on B at the reference after the
250 ms decision, checking cue-before-return order at all three.

## Development before transfer

9665ff7. The December 29 excerpt has 973 reference peaks, 71 paths
with at least two matches, 99 regular B histories before the edge
and zero with a simultaneous qualifying A. No outcomes or estimated
development rate. The constant empirical comparison is undefined.
Keep the fixed comparisons and detector unchanged for all four
reserved excerpts. Do not select another development window.

## After transfer, before checking for hidden pulses or extending coverage

0e82024. Only December 19 had paired forecasts. 27 of 32 verified.
One break in three rises, seven in 24 ordinary returns. Error
.207778 to .206667, tail .415. Only one mixed minute. The one hit,
B path 2578 at 575.76552 s, had a return at 2.229 times its median,
just outside the doubled-interval guard. A's next observed interval
also looked long. A missed intermediate arrival could erase the
entire positive gain. December 29 also overlaps the simultaneous
buoy data in [#68](https://github.com/DenisSergeevitch/whales2human/pull/68)
from 17:20:53 to 17:22:53, with no paired case here.

1. For **every** verified interval ≥1.6 times its median, look for a
   separate intermediate arrival from .65 to 1.35 times the median
   after B, leaving at least half the median until the observed return.
   Use the same filter but require just 2.3 times local background and
   maxima in ±3 ms. Seek simultaneous peaks within 3 ms of both
   B delays. Challenge these matches by shifting one expected delay
   by ±20 and ±40 ms. Keep every possible hit and show how the gain
   changes omitting them, and omitting all ≥1.6 intervals. Do not
   silently reattribute an arrival. Also delete each contributing path.
2. On the original detector test all previously unexamined dates
   within three days either side at the same clock minute, 22:00 UTC
   December 16, 17, 20 and 21, 2023. Use each complete ten-minute
   file. These are additional dates for the same instrument, without
   a claim of confirmed species. Independently of this extension,
   score the next ten minutes on December 19 from 22:10, resetting
   the detector. This tests recurrence on the same date only. Keep
   these analyses separate, with the original support criteria for
   the four additional days. No additional tuning.

## Timing ambiguity before waveform checks

483d4fd. The relaxed search found at least one triple inside all
seven long returns on December 19. Shifted controls also produced
many triples. Omitting all seven changes the gain to −.006. Among
the candidates for the only helpful rise, one at reference tick
28,824,981 has offsets just 6 ticks (120 microseconds) from each
of B's last two sensor offsets. Its interval from B would be
734.10 ms vs a 673.90 ms median (8.93% late). That would remove
the apparent break. The 22:10 follow-up gave 20 verified cases
from 26 forecasts and only one rise. It helped but the earlier cue
adjustment tied. No waveform scores yet.

- Compare each candidate to the B anchor on the **same sensor**
  using 1.2 ms windows of the causal 4–20 kHz signal at full rate,
  searching ±0.4 ms for alignment, absolute normalized correlation.
  For each long gap and shifted search report the closest triple
  by maximum discrepancy of the two offsets, breaking ties by time,
  plus the strongest median waveform match among all triples.
  Shift only the expected second sensor by the same ±20 and ±40 ms.
  Look for small delay errors (≤0.3 ms) and correlation ≥.7 on
  at least two channels. These cutoffs follow the observed timing
  and are diagnostic only. Report which check originally hid any
  such peak. Do not equate competing matches with certain omissions.
- Separately show the Brier result if the earliest tight and
  waveform-supported intermediate within each long gap is used
  instead. Keep every original and alternative decision. Freeze
  this challenge for the four additional dates before inspecting
  them. Paths and carrier species remain uncertain.

## Before looking at a separate instrument on December 19

4e8366e. The 576.49962 s intermediate matched the anchor waveform
on two channels. Including it reversed the gain. The extension
gave 43 verified forecasts, 42 from December 21. Its only helpful
rise also had a close intermediate match, at 54.91706 s. On both
dates the third sensor dropped the intermediate because a nearby
peak was stronger. No shifted control passed either date's dual
check. We still cannot exclude an echo or other sound source.

Can we reconstruct the December 19 timing on the independent buoy
system? Check `2023-12-19--21-55-13--01-42-19.hdf5`, seconds
[852, 874) of Tetra-A for each available recorder. File header,
buoy descriptions and metadata seen, no pressure measurements yet.
Use a 4–20 kHz filter and 0.5 ms RMS maxima over ±3 ms, ≥4× the
slice median. Extract the four-pulse B history ending at 575.76552 s
on the bottom and its original verified return, **excluding**
the candidate. Search for their five-interval-endpoint pattern on
each buoy within ±5 s of the nominal UTC times. Allow 4 ms
discrepancy relative to the anchor for each other pulse. Choose
the shift minimizing maximum absolute discrepancy, then total
discrepancy. Count alternatives separated by >25 ms. Require
a unique cluster before using a buoy as corroboration.

Use the chosen shift to predict the intermediate arrival within
±4 ms. Also check the same windows at ±20, ±40, ±60, ±80 and
±100 ms. Require corroboration on at least two unambiguous buoys,
with fewer than half the control windows occupied and stronger
central peaks than the median control on each. Missing matches
cannot exclude the intermediate. No equivalent simultaneous buoy
recording is listed for December 21. Keep this same-encounter
diagnostic separate from the forecast scores.

## Before checking travel bounds

e12d2f1. The buoy check failed (zero of four). A had competing shifts,
C and D no matches and B had a central peak but five of ten controls
occupied. The best shifts on A and B were −3.238 and −3.709 s.
These are pattern matches only. Check them against an intentionally
loose direct-path allowance using receiver separations. Before viewing
buoy positions choose the maximum separation during seconds 852–873,
plus 50 m for position uncertainty, sensor suspension and drift,
divide by 1,400 m/s and add 30 ms for timing uncertainty. A violation
would be further evidence against the match. Do not recover a new
alignment or claim a violation rules out a reflected path.
