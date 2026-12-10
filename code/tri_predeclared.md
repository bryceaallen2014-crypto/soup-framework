# v240 pre-registration: a triangle (holonomy) action for compact link angles on random spacetime events
Filed 10 Dec 2026 before any code was run. From problems/R2_events_scope.md.

## Setup
Gauge-invariant action at an event z: S(z) = sum over causal triangles x < y < z of W * (1/2) Phi^2 (small-angle form of 1 - cos Phi),
Phi = holonomy x->y->z minus x->z = (1/2) F_mn u^m w^n for a constant field (u = y - x, w = z - y). Exact Poisson average (density 1):
<S> = Int d4u d4w W(xi) e^{-delta (u0 + w0)} Phi^2 / 2 over u, w in the future cone, xi = eps V(x,z), V = pi tau_xz^4 / 24, eps = 0.1.
Rest-frame damping delta -> 0 as in v238d. Two weights of the count n(x,z) (Poisson means):
 W0 = e^{-xi} (all triangles count positively) and W_BD = e^{-xi}(1 - 9 xi + 8 xi^2 - (4/3) xi^3) (the scalar Benincasa-Dowker pattern).
Fields: pure electric E (F_03) and pure magnetic B (F_12), same size. Maxwell's action is proportional to E^2 - B^2, so a Lorentz
invariant finite answer requires S_E / S_B = -1.

## Expectation stated before running
Each triangle's Phi^2 is >= 0, so with W0 the average is a sum of positive terms that a Lorentz-invariant limit could only make
E^2 - B^2 (indefinite) by diverging: W0 must diverge as delta -> 0 with S_E / S_B > 0. Sign-changing weights are necessary.

## Criteria (delta = 0.04, 0.02, 0.01)
- T1 (positive weights fail): W0 responses grow by > 1.5x per halving of delta and S_E / S_B > 0.
- T2 (BD-type weights give Maxwell): W_BD responses change by < 5% from delta = 0.02 to 0.01 and S_E / S_B = -1 within 10% at 0.01.
- T3 (the sign): if T2 passes, report whether the sign is that of E^2 - B^2 (healthy) or its negative.

## Recorded limits
Constant field only (no momentum dependence); small-angle (quadratic) action; weights depend on n(x,z) only; flat spacetime;
averages only, no single-sprinkling noise. A T2 failure means THIS weight fails, not that no weight works.
