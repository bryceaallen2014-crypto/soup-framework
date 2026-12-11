# v301 pre-registration: can the shared degree-6 weight Q (v300) carry healthy, massless light? (variant (a), user option 1)
Filed 10 Dec 2026 (23:40 CST) before computing.

## Clarification recorded first (from v241b's registry entry, read before filing)
With P* the averaged action is proportional to (B^2 - E^2): healthy Maxwell light already needs an overall NEGATIVE link coupling.
v300 found Q's light term = -10 x P*'s, so with Q the healthy sign needs a POSITIVE coupling. The v300 "sign flip" is therefore a
convention, not a stability problem: light and gravity keep separate couplings. The physical questions are W2 and W3.
Q = 1 - 27 xi + 77.5 xi^2 - 62.8333 xi^3 + 19 xi^4 - 2.26667 xi^5 + 0.0888889 xi^6 (exact rationals from v300).

## Criteria (code/qweight.py reuses v243b's triwave2 machinery with W = Q; 80 digits, eps 0.1)
- W1 (constant field): S0_Q at delta 1e-4 equals -10 x S0_P* (S0_P* = -3.1831 = -10/pi) within 1e-6 relative. Expectation: PASS.
- W2 (massless photon): the order-w^2 coefficient S2_Q at delta 1e-3, 1e-4, 1e-5 must behave as P*'s did (finite, at most log growth):
  second differences < 1% of first differences. A power divergence (ratio of successive values > 10) = FAIL.
  Expectation: PASS (Q cancels P*'s three conditions and three more).
- W3 (noise cost): proxy rho = Int tau^11 (e^{-xi} Q)^2 dtau / Int tau^11 (e^{-xi} P*)^2 dtau, normalised by the squared Maxwell
  strengths (x 1/100). Same noise needs the smoothing length larger by rho^(1/(8 x 0.47)); new swerve/noise lower edge
  5.1e-23 m x that factor (v299). PASS if still < 1e-19 m.
## Verdict rule
One weight for light and gravity viable at toy level if W1-W3 pass (gravity side still only via v300's proxy; BD's curvature term not
checked). Otherwise record "one rule, two weights".
