# SEA-T1 s4a_radii - RESULT (13 Dec 2026). Pre-registration: sea/s4a_radii_predeclared.md (SHA-256 8ebecbec...,
# commit 64214e8, pushed before any data was gathered). Code: sea/code/s4a_radii.py.

## Verdict
- S4a as a rule for single dips: INCONCLUSIVE (H needs >= 2 tested hadrons passing; proton PASSES, pion INCONCLUSIVE under
  the strict H-spread rule, kaon UNTESTED). No accepted determination puts a hadron's mass radius above its charge radius by
  more than 1 sigma.
- S4a as a universal rule for bound matter: FAIL (N fails: neutron-rich nuclei carry mass outside their charge radius;
  direction known in advance and disclosed).
- Standard-physics null: meson dominance already predicts the hadron ordering -> any pass is "consistent, not distinctive".

## H - single charged hadrons (primary: r_A from A(t); charge radius r_c)
| hadron | source | mass radius (fm) | r_c (fm) | side |
|---|---|---|---|---|
| p | J/psi-007 (Duran et al., Nature 615, 813, 2023), holographic | 0.755 +/- 0.035 | 0.8409(4) | inside |
| p | same data, GPD model | 0.472 +/- 0.042 | | inside |
| p | same data, Kharzeev scalar-dipole | 0.52 +/- 0.03 | | inside |
| p | lattice (Hackett-Pefkou-Shanahan, PRL 132, 251904), r_A from dipole fits | 0.504 +/- 0.008 | | inside |
| p | lattice, Breit energy radius incl. D-term (secondary) | 0.713 +/- 0.046 | | inside |
| pi+ | lattice (Hackett et al., PRD 108, 114504; m_pi ~ 170 MeV), r_A from monopole fits | 0.408 +/- 0.010 | 0.659(4) | inside |
| pi+ | Belle gamma* gamma -> pi0 pi0 (Kumano-Song-Teryaev, PRD 97, 014020, 2018), quark part | 0.56 - 0.69 (main 0.69) | | straddles |
| K+ | no experiment or lattice GFF; models only (holographic, light-front) | - | 0.56(3) | UNTESTED |

Proton: PASS (all five determinations inside). Pion: lattice inside by ~25 sigma; the only experiment-based value is a
phase-ambiguity band that contains r_c, with its main value above it. Strict reading of the pre-registered H-spread rule ->
INCONCLUSIVE. (Lenient reading - the band is not > 1 sigma above r_c, so it does not contradict - would give PASS; not used.)
Notes: the lattice pion is at m_pi ~ 170 MeV, not physical. The pion Breit energy radius^2 comes out -0.09 +/- 0.15 fm^2:
the Breit-frame energy density is not meaningful for a hadron this light, so no secondary pion value is used.
Secondary flag: the holographic scalar (trace-anomaly) radius of the proton is 1.069 +/- 0.056 fm - OUTSIDE the charge radius
(GPD scalar 0.695 +/- 0.071 is inside). Scalar gluon activity may extend beyond the electromagnetic surface.

## N - composite dips (nuclei): matter (all-nucleon) radius vs charge radius
| nucleus | matter (fm) | charge (fm) | side |
|---|---|---|---|
| 4He | 1.47 - 1.49 (p+4He elastic) | 1.681(4) | inside (weak test) |
| 6He | ~2.28 (4He + 0.81 +/- 0.08) | ~1.97 (isotope shift 1.066 fm^2) | OUTSIDE by ~0.3 fm (~4 sigma) |
| 11Li | 3.29 - 3.55 (interaction cross sections) | ~2.4-2.5 (laser spectroscopy; from memory, not used) | outside |
| 208Pb | 5.63 +/- 0.04 (PREX-II skin 0.283 +/- 0.071) | 5.501 | OUTSIDE by 0.13 fm (2.9 sigma) |
N = FAIL.

## Null comparison
Meson dominance, r = sqrt(6) hbar c / m: charge channel rho(775) -> 0.62 fm; mass channel f2(1270) -> 0.38 fm. Pion
measured/lattice 0.66 vs 0.41. Standard physics already explains why mass sits inside charge in a hadron: the lightest
state that couples to the energy-momentum tensor (a tensor meson) is heavier than the lightest that couples to charge (rho).
