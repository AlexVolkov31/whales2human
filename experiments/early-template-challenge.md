## A stronger alternative, set after the two archive scores

On the first pass the three-gap rule beat the span comparison. In
Dominica, 209 of the 247 extra hits came from stops. A final short
or long gap may suffice. Freeze this diagnostic before computing it.
Keep the main forecasts unchanged.

Group the first two gaps into their mean, retain the final gap, and
use the same log distance and eleven-neighbor vote, counting the mean
twice to retain the weight given to early tempo. This destroys the
order of gaps one and two. Keep W04 stratification. For *all three*
distances (span, full, compressed) also exclude training examples
within 2 ms inclusive on every prefix gap of the test example.
Use identical surviving tests, including the same minimum pool size.
Compare full minus compressed and full minus span, all and continuing,
by held-out group and after every deletion. Record pooled four-click
stops separately. Consider evidence specifically for the early split
only if full minus compressed is positive in both archives on both
subsets and remains positive on every group deletion. This is an
exploratory contrast on reused data, not an independent replication.
Do not retune thresholds or change the original verdict.
