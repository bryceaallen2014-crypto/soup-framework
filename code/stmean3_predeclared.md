# v238d pre-registration: clean confirmation at NEW parameters
Filed 10 Dec 2026 before running these parameters. v238b failed E2 (frame-dependent damping), v238c failed C1 (stability 1.34% > 1%
at eta = 3) and C2 (sign error in the stated invariant: the code's damping corresponds to q^2 = (m cosh eta + i delta)^2 - (m sinh
eta)^2). A post-hoc check with the correct sign (not counted) agreed to 6e-7. This test repeats the claim at parameters never run:
m = 0.15, eps = 0.03, eta = 0, 1, 2, 3, delta in {0.004, 0.002, 0.001}.
- D1 (exact invariance): at every (eta, delta) the boosted average response equals the rest-frame closed form at the same complex
  invariant q^2 = (m cosh eta + i delta)^2 - (m sinh eta)^2 within 0.1%.
- D2 (same limit in every frame): Richardson limits (linear in delta, from 0.002 and 0.001) for eta = 1, 2, 3 equal the eta = 0 limit
  within 1%.
- D3 (a wave operator): the eta = 0 limit's real part is within 20% of +m^2.
