# v261 pre-registration: does a natural link coupling fix alpha, given the derived triangle action and the smoothing window?
Filed 10 Dec 2026 before any of the computations below were run. Follows v201 (no topological number gives 1/alpha ~ 106 at the
grain scale), v241b/v243b (derived triangle action, exactly Maxwell), v260 (smoothing length l_k >= ~1e-31 m).
Literature: none newly read. The Wilson compact-U(1) critical coupling beta_c = 1.0111 (4D hypercubic) is quoted from memory as a
reference value only.

## Clarification recorded first (from reading v243b, not a new result)
v243b's "log running" sits in the w^2 term: S(w) = -10/pi + w^2 (3.21 ln w + B). Relative to the Maxwell term it is a
higher-derivative correction of size (l_k / lambda)^2 ln(lambda / l_k), not a running of the charge. It cannot fix alpha.

## Relation to be tested
Lattice action S = beta * sum over causal triangles of W(n) (1 - cos Phi), the same convention as Wilson's (beta = 1/e^2 on a
hypercubic lattice). v241b: the averaged small-angle action per unit 4-volume (grain units, density 1) is sigma(eps) (B^2 - E^2) with
sigma(0.1) = 10/pi. Expected scaling, because P* removes the ln(eps) term: sigma(eps) = (10/pi)(0.1/eps)^3 = 1/(100 pi eps^3).
Matching (1/2e^2)(E^2 - B^2) in magnitude: e^2 = 1/(2 beta sigma), so
   alpha = e^2 / (4 pi) = 12.5 eps^3 / beta,     with eps = (grain / l_k)^4, grain = 2.1 l_P = 3.39e-35 m.

## Criteria
- A0 (scaling check, code alpha2.py reusing tri4.py's exact 1D form): S_B at eps = 0.05 and eps = 0.2 equals (0.1/eps)^3 x 10/pi
  within 0.1% (delta = 1e-5).
- A1 (natural coupling): for each pre-listed natural beta - 1/(4 pi), 1/(2 pi), 1, 1.0111 (Wilson critical), 2 pi, 4 pi - solve for
  the l_k that gives the observed alpha at the energy hbar c / l_k (Standard Model one-loop running from M_Z: 1/alpha_em(M_Z) =
  127.95, sin^2 theta_W = 0.2312, b_Y = 41/6, b_2 = -19/6). PASS if any lands inside the allowed range 1e-31 - 1e-19 m (v260).
  Expectation written before running: all land at ~1.5 - 2.5 grains (~5e-35 - 8e-35 m), so FAIL: a natural coupling and clean light
  are incompatible.
- A2 (requirement, reported): the beta needed for l_k at the two ends of the allowed range. Look-elsewhere rule: the required beta
  will NOT be compared with other large numbers after the fact; any match would be numerology.
- A3 (secondary, not graded): the gauge field's own noise (v244 law) with v260's coarse-graining exponent assumed, and the l_k it
  would require for 1 m waves - to check whether the photon's own bound, not the scalar's, could reach down to ~2 grains.

## Recorded limits
Small-angle (classical) normalization: quantum renormalization in the Coulomb phase changes e^2 by O(1), irrelevant next to the
expected mismatch but not computed. Flat spacetime; averages; constant fields; one weight (P*); the photon is assumed to be this
triangle action.
