# SEA-T1 s4a_radii - first Sea test. Claim S4a (user, 13 Dec): "the strong force is the structure of the dip, electromagnetism
# its surface". Testable ordering: the mass-carrying structure of a charged dip sits INSIDE its electromagnetic surface,
# i.e. mass radius < charge radius.

Pre-registered 13 Dec 2026 (14:05 CT), before any data is looked up in this session.
Disclosure of prior exposure: CORE.md already quotes the proton (mass ~0.76 fm, Jefferson Lab 2023; charge ~0.84 fm). From
general knowledge I expect the pion's mass radius (from gamma* gamma -> pi0 pi0, Kumano et al. 2018) to sit well below its charge
radius (~0.66 fm), and I know neutron-rich nuclei have neutron skins / halos (matter radius > charge radius). The nuclear part is
therefore a known-direction check, stated in advance so it cannot be quietly dropped.

## Quantities
- Charge radius r_c: PDG / CODATA values (proton, pi+, K+); nuclear charge radii from electron scattering / isotope-shift
  compilations (Angeli-Marinova or newer).
- Mass radius, PRIMARY definition: from the gravitational form factor A(t), r_A^2 = 6 A'(0) / A(0) (energy-momentum tensor;
  the "mass radius" that Jefferson Lab 2023 reports alongside the scalar one).
  Secondary (reported, not decisive): scalar/trace radius (Kharzeev), energy radius including the D-term.
- Sources: experiment-based extractions AND lattice QCD, each taken separately; quark-model-only estimates do not count.
- Nuclei: matter radius = rms radius of all nucleons (point-nucleon), from hadron/proton scattering, parity-violating electron
  scattering (PREX-II, CREX) or interaction cross sections; compared with the charge radius.

## Criteria (fixed now)
- H (single charged hadrons: p, pi+, K+): for every hadron with at least one accepted mass-radius determination, the
  central r_A < r_c. FAIL if any accepted determination has r_A > r_c by more than 1 sigma (combined). A hadron with no
  accepted determination is UNTESTED, not passed. H = PASS if all tested hadrons pass and at least two are tested.
- H-spread (reported): if experiment and lattice disagree on which side r_A falls, that hadron is INCONCLUSIVE.
- N (composite dips, nuclei): ordering holds if matter radius <= charge radius within errors. Report light N = Z nuclei
  (2H, 4He, 12C) - weak test, because the charge radius includes the proton's own size - and neutron-rich ones (6He, 11Li,
  48Ca, 208Pb). N = FAIL if any nucleus has matter radius > charge radius beyond 1 sigma.
- Neutron (neutral dip, no net surface): reported only; S4a gives charged dips a surface, so no ordering is tested.
- Standard-physics null (reported): meson-dominance estimate r = sqrt(6) hbar c / m with the lightest exchange in each channel
  (charge: rho 775 MeV; mass/gravity: f2(1270) tensor or f0 scalar). If standard physics already predicts the ordering, a PASS
  is CONSISTENT ONLY - no unique support for the Sea picture.

## Verdict rule
- S4a as a rule for single dips: PASS if H passes; FAIL if H fails.
- S4a as a universal rule for all bound matter: PASS only if H and N both pass.
- If H passes but the null predicts it: label "consistent, not distinctive".
No criterion will be changed after the data is gathered.
