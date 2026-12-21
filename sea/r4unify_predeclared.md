# R4 pre-declaration: all bands share one tension at the grain (20 Dec 2026, 19:43 CT) - written BEFORE running
Sea reading (user's founding assumption, Dec 13: one perfectly joined soup, no barriers): at the grain every band has the same
strength -> 1/alpha1 = 1/alpha2 = 1/alpha3 at E_grain = 5.8e18 GeV (GUT normalisation for alpha1, required by equal sharing).
SM alone fails (two-loop: 33.5 / 48.8 / 52.1), so extra ghost types (new particles) between the TeV scale and the grain are needed.
Question: what is the SMALLEST extra content that makes the three meet at the grain?

Method (fixed in advance):
- Base: two-loop SM running (sea/code/alpha_grain_running.py). New content added at one common mass M, one-loop above M
  (approximation; two-loop effect of the new content estimated afterwards).
- Menu: vector-like Dirac fermions Q(3,2,1/6), U(3,1,2/3), D(3,1,-1/3), L(1,2,-1/2), E(1,1,-1); Weyl adjoints octet (8,1,0),
  triplet (1,3,0); complex scalars of the same seven reps. Counts 0-3 each. M scanned 1.5 TeV - 1e17 GeV.
- PASS for a candidate: every 1/alpha_i within +-1.5 of their mean at the grain; all 1/alpha_i > 5 up to the grain
  (perturbative); M >= 1.5 TeV if coloured, >= 1 TeV otherwise (LHC, rough).
- Report: the minimal candidates (fewest multiplets), their M and the common 1/alpha_U at the grain.
- R4 PASSES as a route if at least one minimal candidate exists with <= 4 multiplets; FAILS if none with <= 6.
- Proton decay: check the X-boson estimate tau ~ M_X^4/(alpha_U^2 m_p^5) against > 2.4e34 yr.
Honest limits: this reduces three couplings to ONE (alpha_U), it does not derive alpha_U. Many candidates may pass (look-elsewhere):
minimality is the only selection rule, declared here.
