# v334 shed — amendment (11 Dec 2026, after the first run, before any valid result)

Recorded: on the pre-registered grid (N = 64, L = 5.5, spacing h = 0.175) the Q = 1 knot UNWOUND (Q -0.91 -> 0 by step ~600,
E -> 0), the grid-scale unwinding already seen in v179. By the validity rule that run is invalid. No Q = 2, 3 run had started.
Amendment: same test, same criteria (C1, C2, G1, G2 unchanged), on the spacing where knot.py's Q = 1 knot held (4 Dec,
h = 0.127): N = 72, L = 4.5 (h = 0.1268). A box this tight can only squeeze large-Q knots and RAISE E(2), E(3), which works against
C1 concavity; a C1 PASS is therefore conservative. If any run unwinds again, T1 is recorded as not computable at this cost.

## Run-length note (11 Dec ~21:25, criteria unchanged)
Gradient flow lowers E monotonically, so a run's last energy is an upper bound on its minimum. Q = 1 converged (3900 steps);
Q = 2 (2,1) stopped at 4400 steps (still drifting ~1e-4 per 100 steps). The remaining runs (1,2), (3,1), (1,3) are capped at
3000 steps. C1 uses these upper bounds (conservative: they can only make concavity harder); C2's exponent p from them is
recorded as approximate.
