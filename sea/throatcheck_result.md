# SEA-T12 result (blind) and SEA-P10 status - 15 Dec 2026, after pre-registration commit 82ad347
Pre-registration: sea/throatcheck_predeclared.md. Code: sea/code/throatcheck.py. Convention E^2 = p^2 + m^2 + delta E^4,
E_QG,2 = 1/sqrt(|delta|); R = E_grain / bound; allowed |xi| < R^2. E_grain = 5.8e18 GeV.

| Sector (sign) | Source | Bound E_QG,2 | R | Verdict |
|---|---|---|---|---|
| neutrinos, flavour-universal (superluminal) | Borriello, Chakraborty, Mirizzi 2013 (PeV nu, no nu->nu e+e-) | 1e-4 E_Pl | 4.8e3 | PASS |
| neutrinos, flavour-DEPENDENT | IceCube 2022, Nature Phys. 18, 1287 (c6_tautau < 3e-42 GeV^-2) | 47 E_Pl | 0.010 | FAIL |
| hadrons (superluminal) | Pierre Auger 2022, JCAP 01, 023 (delta_had,2 < 1e-57 eV^-2, 5 sigma) | 2.6 E_Pl | 0.18 | FAIL |
| photons (subluminal) | Pierre Auger 2022, same (delta_gamma,2 > -1e-58 eV^-2) | 8.2 E_Pl | 0.058 | FAIL |

Per the pre-registered sign rule, the picture survives a one-signed failure only if the opposite sign is allowed:
hadrons would have to be SUBLUMINAL, photons SUPERLUMINAL (superluminal photons not covered by this check), and the neutrino
effect FLAVOUR-UNIVERSAL to better than 1e-4. The picture supplies none of these. OVERALL T12: FAIL for an order-one quadratic
effect at the grain (three of four sectors), pending the user's decision.

Reading: three independent sectors push |xi| below ~0.03 (hadrons), ~0.003 (photons) and ~1e-4 (flavour differences). The data
no longer allow the grain to show itself through order-one dispersion. The clean reading of S25 is that the standoff flow is
PERFECT below the grain (xi ~ 0): the rest frame stays hidden right up to ~E_grain, and dispersion/threshold effects are absent.

SEA-P10 (Higgs standoff = Standard Model): ALIVE. Isotope-shift (King-plot) nonlinearities seen so far (Yb+, Ca+) are attributed
to nuclear structure; no Higgs-attributed deviation; LHC light-fermion Higgs couplings consistent (electron only bounded).
