# v292 pre-registration (paper scoping): can SU(3) colour EMERGE from Gyre's three-state grains (as light did, v235-v243)?
Filed 10 Dec 2026 (21:22 CST) before computing. User chose option 2 after asking whether any model derives quarks / the strong force.
Context: no model derives SU(3) itself; emergence (Wen-Levin string nets, parton constructions) is the route closest to Gyre.

## Kill checks (paper; computed in code/emergsu3.py)
- K1 information per link: emulating continuous SU(3) on a lattice needs SU(3) itself or a large finite subgroup; the largest
  crystal-like subgroups have 1080 elements (Bhanot-Rebbi-type finite-group approximations). Gyre's link carries 3 states.
  FAIL if 3 states fall short of the minimum by more than 2x in bits. Expectation: FAIL (1.58 vs 10.1 bits).
- K2 the Z3 route (keeps exactly three states = the centre of SU(3)): structural facts fixed now from the literature (Creutz, Jacobs,
  Rebbi 1979): 4D Z3 gauge theory has a single first-order transition, no Coulomb phase, no asymptotic freedom. Check: N-ality and a
  Y-junction (three units of Z3 flux sum to zero) - structural PASS expected. Scale: a first-order transition cannot be tuned to a long
  correlation length, so the confining scale stays at the grain scale (v290 K2: 2.6e38 x). Expectation: N-ality PASS, scale FAIL.
- K3 parton route (qutrit grain = SU(3) fundamental as a GLOBAL symmetry; emergent SU(3) GAUGE needs each site to be a colour-singlet
  of three fermionic partons). Site dimension of colour-singlet three-parton states = C(D+2, 3) for D internal (flavour x spin) states.
  FAIL if C(D+2,3) = 3 has no integer solution (a qutrit cannot be such a site). Expectation: FAIL (values 1, 4, 10, 20, ...).
- K4 chiral quarks: any lattice route meets fermion doubling (Nielsen-Ninomiya); Gyre's escape needs the v224 bill (nu_R x 3 +
  grain-scale mirror sector) and fails on random events without it (v268). Recorded, not recomputed. Expectation: FAIL without the bill.
## Verdict rule
Emergent SU(3) from three-state grains is viable at paper level only if K1, K2 (scale) and K3 pass or have a principle-free fix.
Otherwise: SU(3) stays borrowed; record what a future principle would need (>= ~10 bits per link, a tunable continuous transition,
the chirality bill).
