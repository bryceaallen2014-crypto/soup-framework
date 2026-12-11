# v298 pre-registration (paper): can light be a pattern in the SAME field that makes baryons? (V2's one-field idea; user image)
Filed 10 Dec 2026 (23:08 CST) before computing. Option 1 after the image detail "everything shimmers in one field; objects are the
parts assigned colour".

## Setup (V2): baryons = Skyrme knots of U (unit 4-vector); n = U sigma3 U^dagger (Hopf projection); light = Ranada field
F_ij = n . (d_i n x d_j n). Small ripples of U are pions (mass m_pi = 139.6 MeV; f_pi = 92.1 MeV).
## Kill checks (computed in code/onefield.py)
- K1 screening: F is bilinear in ripples, so its field falls off at least as exp(-2 m_pi r): range hbar c/(2 m_pi) ~ 0.7 fm, an
  effective photon mass ~2 m_pi ~ 279 MeV. Compare with the photon-mass limit m_gamma < 1e-18 eV (PDG). FAIL if the ratio > 1e3.
  Expectation: FAIL by ~1e26.
- K2 chiral-limit escape (m_pi -> 0): far from a knot the ripple field falls as a power (Skyrmion pion tail ~1/r^2; derivative
  ~1/r^3), so F ~ (d n)^2 falls as ~1/r^6, not Coulomb's 1/r^2. FAIL if the falloff exponent differs from 2 (structural).
  Expectation: FAIL (6 vs 2). Coulomb's law is tested to parts in 1e16 (inverse-square exponent).
- K3 superposition: F is quadratic in n, so two light waves in the same field do not add linearly; light-by-light scattering would be
  O(1) at field strengths where QED gives ~alpha^2 (E/E_crit)^2. FAIL (structural).
- K4 (recorded, not graded): Gyre's current light (angle links on grains, v235-v243) is massless, linear and Coulombic; "one field"
  survives only as "one substrate" - light and baryons as different collective modes of the same grains.
## Verdict rule
If K1-K3 fail: V2's one-field light is excluded; the image's "one shimmering field" maps onto one substrate of grains (V5), not one
continuum field. No principle adopted.
