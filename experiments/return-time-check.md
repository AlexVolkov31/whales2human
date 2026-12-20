# Timing sensitivity decision

The [first plan](return-time-plan.md) gave 83 returns, with 1207.495 ms
mean absolute error for history and 1219.785 ms after adding the cue.
The shortest wait was 0.4 ms. A nearly simultaneous mark could fall on
the other side of the forecast clock with a small change in annotation.

Before computing a sensitivity score, change one condition. Remove waits
up to and including 50 ms, the time scale already specified in the plan.
Refit on the remaining dates using the same method and unchanged clock.
This is post hoc and conditions further on the outcome. It cannot rescue
the primary result or establish reaction time. Do not tune the buffer.
