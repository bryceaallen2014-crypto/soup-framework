# v174 pre-registration: do moving and bound knots source both gravity fields correctly? (2026-12-08 23:20)

**Problem:** SG1 (resolving v173 by fix 2) and K1 (moving knots). **Connections:** C11.

## Brainstorm summary
- Constraints: all materials fall alike (MICROSCOPE ~1e-15): kinetic and binding energy must gravitate like rest energy.
  In the two-field rule, A is sourced by energy E and B by E + (integrated stress P) (1D analogue of rho + 3p). A body at
  rest that is bound by its own forces must have time-averaged P = 0 (virial / von Laue) for its binding and internal
  motion to gravitate correctly. A moving body must have P/E = v^2 (relativistic momentum flux).
- Past failures: v173 V1/V2 (graininess, post-hoc 0.27 (a/w)^2). Wider knots used here to keep graininess ~0.3%.
- Alternative that would be ruled out: binding/kinetic energy not sourcing B, giving a mismatch equal to the binding
  fraction (13.4% for the breather below).
- Why simulate: internal motion of a bound object on a grainy chain is dynamic; no closed form on the lattice.
- Pre-mortem: failure of B1 would mean bound systems gravitate wrongly in the soup (equivalence-principle violation).

## Variant count: variant 2 of 3 for the two-field rule (v173 was 1).

## Model
Chain of grains (a = 1), inertia I = 1, energy sum[ I/2 theta_t^2 + K (1 - cos(dtheta)) + U (1 - cos theta) ],
K = 81.84, U = 1 (knot width w = 9.05 grains, light speed c = sqrt(K) = 9.05 grains per unit time, gap omega0 = 1).
Velocity-Verlet, dt = 0.01. Stress P = sum[ I/2 theta_t^2 + K(1 - cos dtheta) - U(1 - cos theta) ].
- B1: sine-Gordon breather, internal frequency Omega = 0.5 omega0 (binding 13.4% of two free knots), periodic chain
  of 600 grains, started from the exact continuum form at t = 0 (theta = 0, theta_t = 4 sqrt(1-Omega^2) / cosh(sqrt(1-Omega^2) x / w)), run 20 internal periods.
- M1, M2: single 360-deg knot moving at v = 0.5 c on a 600-grain chain with a 2 pi twisted periodic boundary,
  started from the exact boosted form, run for time 300.

## Predictions
- B1: |time-averaged P| / E < 1%.
- M1: time-averaged P / E = v^2 = 0.25 within +/- 0.01.
- M2: knot width (inverse of maximum slope) relative to the knot at rest = 1/gamma = 0.866 within 2%.
- Verdict: PASS if B1, M1 and M2 hold.
