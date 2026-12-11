# v313 pre-registration: does a 2D-3D boundary running through every point give dark energy that "never thins out" (w = -1)?
Filed 11 Dec 2026 (15:40 CST) before computing. User option 2 (15:33), after recording the reading "dark energy = uniform tension of
the 2D-3D boundary through all of space; value an input".

## Two readings of "the boundary is everywhere"
- R-A (local): horizons through every point at the grain/ledger scale (Jacobson 1995's local horizons). The tension is a property of
  each patch of spacetime, the same in every frame, so its stress is proportional to the metric: w = -1 exactly, by symmetry. Any
  drift comes only from Planck-scale ledger detail, which v255 bounded at (H l_P)^2 ~ 1e-122. Prediction: w = -1 to ~1e-120; this
  reading cannot produce DESI's hint (it is LambdaCDM's background, delta chi2 = 0 by construction).
- R-B (each point's own cosmic horizon): every point carries its own future-event horizon, and the tension is the equipartition energy
  of the trits on it spread over the volume inside. With one trit per 4 ln 3 Planck areas, E = (1/2) N k T with N = A/(4 ln 3 l_P^2)
  and T = 1/(2 pi R): rho = 3 c^2 M_P^2 / R^2 with c^2 = 1/(2 ln 3), c = 0.674 - FIXED, no free number (Li 2004 form, v251).
## Criteria (code/everyw.py, R-B only; R-A is analytic)
- E1 (R-B): at the fixed c = 0.674 (background refitted, same data as v251/v283), delta chi2 vs LambdaCDM. Kill line +9.
  Expectation: FAIL (~ +45; v251's profile gave +45 at c 0.7). Reported: w today and at z = 1.
- E2 (verdict): if R-B is killed, "never thins out" holds only in the local reading R-A, where w = -1 EXACTLY: Gyre's boundary-
  everywhere dark energy is then a true cosmological constant, and any confirmed drift (DESI) needs one of the rival mechanisms
  (QCD v283, particle-making v310, the 4 Dec dark-matter drain).
## Recorded limits
Equipartition per trit (1/2 k T) is Padmanabhan's rule carried over, not derived for trits; R-A's symmetry argument assumes the
boundary tension is local and frame-independent.
