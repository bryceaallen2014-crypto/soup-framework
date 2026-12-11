# v315 pre-registration: can Gyre's grain-scale mirror sector (v224) be the dark matter? (DM1)
Filed 11 Dec 2026 (16:10 CST) before computing. Design note: problems/DM1_mirror_dark_matter.md.

## Method (code/mirrordm.py; arithmetic)
Mirror mass m in [1e18, 1.22e19] GeV (grain scale). Hottest allowed reheating: H_I,max = 4.7e13 GeV (r < 0.036), T_rh,max = 0.25
sqrt(m_P H_I,max). Upper bound on the relic abundance, made deliberately generous: assume the PIDM freeze-in would give 1e10 x the
observed dark matter at m = T_rh (far above any published value), then multiply by the Boltzmann suppression exp(-2(m - T_rh)/T_rh).
Inflationary gravitational production: generous bound 1e10 x observed at m = H_I, times exp(-2 pi m / H_I).
## Criteria
- M1: PASS if the larger bound reaches Omega h^2 >= 0.012 (one tenth of observed) for some m in range. Expectation: FAIL by hundreds
  of orders (log10 bound ~ -300 or below).
- M2 (reported, from the design note): mirror partners carry Standard Model charges; only neutral bound states could serve.
- M3 (reported): the largest mirror mass that PIDM production could make in the right amount with T_rh,max (order 1e16 GeV), and
  whether Gyre has a scale there (the smoothing length gives ~2 - 160 TeV).
- Verdict: if M1 fails, the grain-scale mirror sector cannot be the dark matter; dark matter stays an input (borrowed cold dark matter).
## Recorded limits
SMG gap identified with the grain mass (v224); generous prefactors; reheating instant (gamma = 1); no non-thermal Planck-scale
production mechanism of Gyre's own (none is known).
