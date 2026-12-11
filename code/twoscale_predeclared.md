# v304 pre-registration: escape route (c) - one coupling, two smoothing scales (pairs for gravity, triangles for light)
Filed 11 Dec 2026 (00:20 CST) before computing. User option 1 after v303. The scalings below were worked out by hand while drafting
(same derivation as v303); the numbers are computed in code/twoscale.py.

## Setup
One coupling kappa, one weight Q, grains at rho = l^-4. Pairs smoothed at eps_g, triangles at eps_L (both <= 1); l_g = eps_g^(-1/4) l,
l_L = eps_L^(-1/4) l. From v303's two matching conditions:
  l^4 = A l_L^12 / l_g^6,   A = alpha lambda_Q C_L / l_P^2   (lambda_Q 32.66, C_L 0.0318).
Bounds: l_L in the swerve/noise window 1.2e-22 - 1e-19 m (v299/v301); gravity is Newtonian (no nonlocality) down to 52 micrometres
(Eot-Wash torsion balance), so l_g <= 5.2e-5 m; l <= l_L and l <= l_g (eps <= 1).
## Criteria
- E (existence): some (l_L, l_g, l) satisfies all bounds. Expectation: PASS (needs l_g >~ 1e-18 m, i.e. gravity smoothed coarser than light).
- D1 (equal scales, v303): fails - recorded, not recomputed.
- D2 (scale from the model): take the grain spacing l = the ledger spacing 2 sqrt(ln 3) l_P = 2.096 l_P (C22, already in CORE_MODEL; an
  ASSUMPTION that bulk grains and horizon ledger share one spacing). Then l_g = (A l_L^12 / l^4)^(1/6), proportional to l_L^2.
  PASS if some l_L in the window gives l_g <= 5.2e-5 m with eps_g, eps_L <= 1. Expectation: PASS for l_L <~ 6e-20 m.
- Reported: l_g range over the window; the narrowed l_L window; whether any number (alpha or G) becomes predicted (expectation: no -
  alpha is traded for the free scale l_L; the link becomes l_g ~ l_L^2 / l_P).
## Recorded limits
v303's limits (tree level, averaged, C_L to O(100)); D2 is an assumption, not a derivation; gravity's nonlocality is assumed to show only
below l_g; noise of the pair sum at eps_g not checked.
