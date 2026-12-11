# v284 pre-registration: fork DE3 decided (adopt QCD dark energy) - its failable prediction (Gyre prediction 7)
Filed 10 Dec 2026 (19:50 CST) before computing.

## Decision recorded
DECIDED (user, 10 Dec 2026 19:47, option 1, fork DE3-a): Gyre adopts the refined QCD dark energy of Lee, van de Bruck, Di Valentino,
Van Waerbeke & Zhitnitsky (arXiv 2606.20036; tested in v283) as its dark-energy reading: rho_DE = 3 Hbar H beta(z)/(8 pi G),
Hbar = c_H (8 pi G/3) Lambda_QCD^3, logistic switch beta(z) with beta(-1) = 1. Borrowed, not derived. Inputs: Hbar (replaces Lambda;
natural size, v283 Q3) and the switch's z_q, dz_q. The switch form (logistic) is frozen now; variant budget for DE3 = 3, none used.
The moratorium requires a failable prediction: this file is it.

Data disclosed before filing: DESI DR2 Lyman-alpha BAO at z = 2.33: DH/rd 8.632 +- 0.101 (1.17%), DM/rd 38.99 +- 0.53 (1.36%).
These points are already inside the v283 fit, so F2 below is a record, not a test.

## Forecast quantities (computed from the v283 fit; same pipeline code/cosmo.py)
Envelope = all parameter sets within delta chi2 <= 1 of the v283 best fit (profile in z_q, others refitted), plus the best fit.
- F1: rho_DE(z)/rho_DE(0) at z = 1, 1.5, 2, 3 (best fit and envelope); phantom-crossing redshift z_x (envelope); w0 and w(z = 1).
  Same for the LambdaCDM (1 at all z) and CPL best fits (code/zas_baselines.json).
- F2: predicted DH/rd and DM/rd at z = 2.33 for QCD-DE, LambdaCDM and CPL best fits; pulls against DR2.
- F3: separation QCD-DE minus LambdaCDM in DH/rd and DM/rd at z = 2.33 (percent), and the fractional error a future measurement
  needs for a 3-sigma separation (|separation|/3). Expectation: separation < 1% (under one DR2 sigma); required error < ~0.35%.
  Expectation consequence: Lyman-alpha BAO alone will not decide DE3 soon; the decisive tests are K1-K3.

## Kill lines (fixed now; numbers are filled in from F1 by the code, rule as written here)
- K1 (fading): QCD-DE requires rho_DE(z ~ 2-3)/rho_DE(0) <= the envelope maximum at z = 2.5 (F1). A reconstruction of rho_DE(z) from
  future data (DESI DR3 / Euclid + CMB + SN) finding rho_DE(2.5)/rho_DE(0) above that maximum by > 3 sigma kills DE3-a.
- K2 (global fit): rerun of v283 (qcdde2.py, unchanged) on a newer data release: delta chi2 >= +9 vs LambdaCDM kills DE3-a;
  delta chi2 >= 0 (no preference) removes its empirical support and returns Lambda to an input.
- K3 (phantom crossing): QCD-DE requires w > -1 today and a crossing of -1 at z_x within the envelope (F1). A measured w(z) that
  stays above -1 for all 0 < z < 1.5, or is below -1 today, at > 3 sigma kills DE3-a.
Gyre prediction 7 (to go on problems/predictions_0209.md): dark energy fades into the past - rho_DE(3)/rho_DE(0) ~ F1 value, w crosses
-1 at z_x; distinguished from LambdaCDM (1) and from the CPL fit at z = 3 (F1).

## Recorded limits
Envelope from a one-dimensional profile (z_q) with others refitted, delta chi2 <= 1 - a rough 1-sigma band, not a posterior.
Compressed CMB; no perturbations; no forecast of future survey errors is assumed (F3 states the requirement instead).
