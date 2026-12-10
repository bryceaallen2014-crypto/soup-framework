# v238b pre-registration: exact average response of the causal-set wave operator - frame independence with the cut-off removed
Filed 10 Dec 2026 before any code was run. Fix 1 from the v238 failure analysis (problems/R1_light.md).

## Idea
Averaged over Poisson sprinklings (density 1), the Benincasa-Dowker operator of v238 becomes exact:
E[B phi](x) = (4/sqrt6) sqrt(eps) [ -phi(x) + eps Int_{past of x} dV K(tau) phi(y) ],  K = e^{-xi}(1 - 9 xi + 8 xi^2 - (4/3) xi^3),
xi = eps pi tau^4 / 24, tau = proper time from y to x (from E[(1-e)^n n(n-1)...] for Poisson n). The kernel depends only on proper
time. v238 failed because a sharp cut at fixed depth (a rest-frame choice) dominated. Here the cut is replaced by a soft damping
e^{-delta t} in the same rest frame and delta is sent to 0. Waves as in v238: m = 0.2, eps = 0.05, rapidity eta = 0, 1, 2, 3.
Reduced to a 2D integral over (tau, t) after the angular average; computed numerically (Gauss-Legendre in tau, fine grid in t).

## Criteria
- E0 (numerics are right): at eta = 0 the numerical result matches the closed form (inner integral = tau K_1(s tau)/s, s = delta - i m)
  to 0.1% at every delta used.
- E1 (a wave operator): as delta = 0.02, 0.01, 0.005, 0.0025 the rest response converges (last two differ by < 1%) and its real
  part is within 15% of +m^2 (the sign found in v238).
- E2 (relativity of the average): at the smallest delta, the complex responses for eta = 1, 2, 3 equal the rest response within 1%.
- E3 (diagnosis confirmed): with the sharp depth cut of v238 (delta = 0, t <= T) the eta = 3 response differs from eta = 0 by more
  than 20% at T = 8 and at T = 10.

## Recorded limits
Tests the AVERAGE operator only: per-sprinkling noise (15x the signal in v238) is not addressed, and a real universe is one
sprinkling. Scalar (component) operator; no links, ice rule or Gauss law on events. Flat spacetime.
