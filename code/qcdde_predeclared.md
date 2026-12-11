# v275 pre-registration: are quarks tied to dark energy through the horizons? (QCD theta-vacuum dark energy vs data)
Filed 10 Dec 2026 before computing. User's idea (10 Dec): in the original model quarks were gaps/throats in the 2D bit matrix (their
fractional charges from the vacuum angle theta = 2 pi/3, Witten effect, 4 Dec); the 2D boundary is now every horizon (snowglobe), and
horizons may set dark energy - so quarks may be tied to dark energy.
Literature read for this test (disclosed): Urban & Zhitnitsky, arXiv 0909.2684 and 0906.2162 (QCD theta-vacuum / Veneziano ghost in a
universe of size ~1/H: rho_DE ~ c 2 N_f |m_q <qq>| H / m_eta' ~ H Lambda_QCD^3); Cai et al. arXiv 1011.3212, 1201.2494 (rho = alpha H
and alpha H + beta H^2 fitted to older data); Zhitnitsky arXiv 2506.14182 (a refined 2025/26 version with w crossing -1 - NOT tested here).

## Criteria
- Z1 (size): with f_pi = 92 MeV, m_pi = 135 MeV, m_eta' = 958 MeV (GMOR: 2 N_f |m_q <qq>| ~ f_pi^2 m_pi^2), find the coefficient c
  that matches the observed dark energy today. PASS if 0.1 <= c <= 10. Expectation: c ~ 0.1 (borderline).
- Z2 (shape, the real test): flat universe with rho_DE = alpha H, so E^2 = Om a^-3 + Or a^-4 + O_g E, O_g = 1 - Om - Or (no extra
  parameter beyond LambdaCDM). Fit DESI DR2 BAO + compressed Planck + Pantheon+ (code/cosmo.py). Graded as v251: excluded if
  delta chi2 >= +9 vs LambdaCDM (1402.114), favoured if <= -3.84. Expectation: EXCLUDED - DE growing with H in the past puts too much DE
  at z ~ 1-2.
- Z3 (one variant, budget 1): rho_DE = alpha H + beta H^2 (Cai et al.); beta acts like a rescaled G at all times; same grading.
  Expectation: excluded or no better than LambdaCDM (beta driven to ~0).
- Z4 (Gyre link, stated now): even if Z2 or Z3 passed, Gyre would be borrowing the mechanism - the throats-with-theta = 2 pi/3 picture
  does not by itself give the ghost's H Lambda_QCD^3 term. The link would be "same ingredients (QCD theta-vacuum, horizon size)", not a
  derivation.

## Recorded limits
Simplest forms only; Zhitnitsky's refined model (w crossing -1) not tested; compressed CMB; no perturbations; no interaction with matter.
