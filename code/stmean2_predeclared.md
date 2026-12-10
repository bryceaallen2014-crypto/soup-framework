# v238c pre-registration: does the boosted mismatch of v238b vanish as the damping goes to zero?
Filed 10 Dec 2026 after v238b was graded (E0 pass, E1 partial: 2.7% step change > 1%, E2 FAIL: eta = 3 off by 24% at delta 0.0025,
E3 pass) and before any of the computations below were run.
Observation from v238b that motivates this (stated before testing): the eta-differences roughly halve when delta halves, and a damping
e^{-delta t} in the rest frame acts on a wave boosted by eta like a damping delta cosh(eta) would on a wave at rest.
Same operator, waves and code as v238b (stmean.py), adding delta = 0.00125.
- C1 (limit): Richardson extrapolation to delta -> 0 from delta = 0.0025 and 0.00125 (linear in delta) gives responses for
  eta = 1, 2, 3 equal to the eta = 0 limit within 1%; and the extrapolation is stable: using (0.005, 0.0025) instead changes each
  limit by < 1%.
- C2 (invariant form): at each delta in {0.005, 0.0025, 0.00125} and eta in {1, 2, 3}, the boosted response equals the rest-frame
  closed form at the same complex invariant q^2 = (m cosh eta - i delta)^2 - (m sinh eta)^2 within 0.5%.
