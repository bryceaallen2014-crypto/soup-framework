# v236 pre-registration: an ice rule on RANDOM points (charges as defects, Coulomb phase)
Filed 10 Dec 2026 before any code was run. Follows v234 (spin-ice route) and v235 (angle links on random points pass).

## Question
Can the links of a random grain graph carry a local ice rule (net flow into every grain = 0, i.e. Gauss's law) such that
(a) the rule-obeying states form a Coulomb phase (the classical precondition for emergent light in quantum spin ice), and
(b) rule violations behave as free electric charges with a Coulomb (1/r-type) interaction?

## Model
Graph: periodic Delaunay mesh of N = 8000 random points in the unit 3-torus (as v235). Link variable f_e in {-1, 0, +1}
(three states; matches the three-state ledger, fork H). Ensemble: every configuration with zero net flow at every vertex,
equally weighted (classical, infinite temperature within the ice manifold). Sampling: worm algorithm (open string of flow,
head moves along a uniformly chosen incident edge, acceptance min(1, deg(v)/deg(w)), so open configurations are uniformly
weighted; the closed ones are uniform ice states). Written in C.

## Criteria
- I1 (two states are not enough): fraction of odd-degree vertices on the random graph lies in [0.3, 0.7]. Meaning: with two-state
  links (+-1) at least that fraction of grains must carry a charge, so a random grain graph NEEDS a third (zero) link state.
- I2 (Coulomb phase): coarse-grained field B(k) = sum_e f_e d_e exp(i k . mid_e). At |k| = 2 pi: longitudinal/transverse ratio
  <|k^.B|^2> / (<|B_perp|^2>/2) < 0.1. Transverse spectrum flat (entropic Maxwell stiffness): T(2 pi) / T(2 pi sqrt2) in [0.7, 1.43].
- I3 (free charges with Coulomb law): from the open-worm head-tail statistics, the pair weight G(r) of a +1/-1 defect pair (per
  available vertex pair) on r in [0.08, 0.5]. PASS if ln G is fit linearly in the periodic Coulomb Green's function g(r) with
  slope > 0 and R^2 >= 0.9, AND that fit beats a confining form ln G = a - r/xi (higher R^2), AND G(0.4..0.5)/G(0.1..0.15) > 0.3
  (deconfined: no exponential fall-off).

## Recorded limits
Classical ensemble only: no ring-exchange dynamics, so this tests the Coulomb phase and charge deconfinement, not quantum light.
Random points in space, not random spacetime events (Lorentz not tested). One mesh size.
