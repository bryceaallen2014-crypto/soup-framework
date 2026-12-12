# v331 pre-registration: independent check of the 4 Dec model's growth win (v330) on data it never saw
Filed 11 Dec 2026 (19:15 CST) before computing. User option 3 (18:49). v330's growth data (DES Y6 S8, SDSS DR16 f sigma8) were used on
3-4 Dec when the 4 Dec model was picked; Planck PR4 lensing was used in its 4 Dec accuracy follow-up. These are EXCLUDED here.

## Independent data (found before filing)
- KiDS-Legacy cosmic shear (Wright et al. 2025): S8 = 0.815 +0.016 -0.021 (used symmetric, sigma 0.0185).
- ACT DR6 CMB lensing alone (Qu et al. 2024): S8_CMBL = sigma8 (Omega_m/0.3)^0.25 = 0.818 +- 0.022.
- Reported only (overlap or partial): ACT DR6 x DESI Legacy galaxies S8 = 0.772 +- 0.040; ACT + SPT + Planck lensing S8_CMBL = 0.825
  (+0.015 -0.013, includes Planck).
## Method (code/indepgrowth.py)
Model sigma8 and S8 from v330 (same growth code, same amplitude); Omega_m = 0.3 (S8/sigma8)^2. Independent chi2 = KiDS-Legacy S8 term +
ACT DR6 S8_CMBL term, for LambdaCDM, QCD, particle-making, the 4 Dec model and overshoot.
## Criteria
- I1: the 4 Dec model's growth advantage is CONFIRMED if its independent delta chi2 vs LambdaCDM <= 0; REFUTED if >= +4; otherwise
  INCONCLUSIVE. Rough expectation made while drafting: mildly worse than LambdaCDM (KiDS-Legacy and ACT lensing sit near 0.815-0.82,
  above the model's 0.79) - INCONCLUSIVE leaning against.
- Reported: each model's independent delta chi2 and the two pulls.
## Recorded limits
S8 and S8_CMBL treated as independent Gaussians; model amplitudes from v330's simplified normalization (no transfer-function
differences); single-number summaries of surveys rather than full likelihoods.
