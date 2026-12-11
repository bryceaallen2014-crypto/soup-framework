# v283 pre-registration: Zhitnitsky's refined QCD dark-energy model (v275 follow-up) vs DESI DR2 + Planck + Pantheon+
Filed 10 Dec 2026 (19:55 CST) before computing. User chose thread 3 (follow-up to v275, which excluded rho_DE = alpha H by delta chi2 +264).

Literature read for this test (disclosed): Van Waerbeke & Zhitnitsky, arXiv 2506.14182 (model, illustrative activation histories, no fit);
Lee, van de Bruck, Di Valentino, Van Waerbeke & Zhitnitsky, arXiv 2606.20036 ("Evolving Dark Energy Is Vacuum Energy After All"; fits).
Their reported result (CMB-SPA + Pantheon+ + DESI DR2, full CMB likelihoods): QCD-DE delta chi2 = -10.84 vs LambdaCDM, w0waCDM -11.00;
CMB-SPA + DES-Dovekie + DESI: z_q = 0.68 (+0.31 -0.14), dz_q = 0.82 (+0.13 -0.18), Hbar = 58.8 km/s/Mpc.

## Model (their eqs. 15-17, 22)
rho_DE = 3 Hbar H beta(z) / (8 pi G);  H^2 = (8 pi G/3) rho_matter+radiation + Hbar H beta(z)
beta(z) = A_q / (1 + exp((z - z_q)/dz_q)),  A_q fixed by beta(z = -1) = 1 (not free).
In units of H0 (b = Hbar/H0): E^2 = X(z) + b beta E, X = Om (1+z)^3 + Or (1+z)^4; flatness fixes b = (1 - Om - Or)/beta(0).
E = b beta/2 + sqrt((b beta/2)^2 + X). Free parameters: h, omega_b, omega_c, z_q, dz_q (5, same count as w0waCDM).
Priors as theirs: 0 < z_q < 3, 0 < dz_q <= 3. Fit with code/cosmo.py (compressed Planck distance priors, DESI DR2 BAO, Pantheon+).
Baselines on file (code/zas_baselines.json): LambdaCDM chi2 1402.114; CPL (w0wa) 1395.473 (delta -6.64).

## Criteria
- Q1 (fit, the main test): delta chi2 vs LambdaCDM. Two extra parameters, so graded by AIC (delta AIC = delta chi2 + 4):
  PASS (data prefer it) if delta chi2 <= -4; EXCLUDED if delta chi2 >= +9; otherwise INCONCLUSIVE.
  Expectation: delta chi2 between -8 and -3 (about CPL's -6.6 in this pipeline; compressed CMB is weaker than their full CMB-SPA).
  Also report best z_q, dz_q, Hbar and compare with their CMB-SPA+DD+DESI values (agreement within their 2 sigma = reproduced).
- Q2 (control: is the QCD H-proportionality doing the work, or the switch?): same switch on a constant, rho_DE = rho_0 beta(z)/beta(0)
  (no H factor; same two parameters). QCD form "carries weight" if it beats this control by delta chi2 <= -4.
  Expectation: QCD form beats the control (the control is phantom at all times; the data want w > -1 today).
  Second control already on file: CPL (w0wa). Report QCD-DE minus CPL; "as good as a generic 2-parameter fit" if within 2.
- Q3 (size): Hbar = c_H (8 pi G/3) Lambda_QCD^3 (their eq. 9). With Lambda_QCD = 100 MeV (their choice) and c_H = cbar_H x 0.05
  (their eq. 7 note, m_q ~ 5 MeV), report c_H and cbar_H for the fitted Hbar. PASS if 0.1 <= cbar_H <= 10. Expectation: cbar_H ~ 0.4 (PASS).
  Also report Lambda_QCD = 200 MeV (factor 8) as a sensitivity line, not graded.
- Q4 (the switch, stated now): beta(z) is a two-parameter logistic chosen by the authors, not derived; the QCD mechanism gives the size
  (Q3) and the H factor, but no reason for z_q ~ 0.7. Recorded as an unexplained input whatever the fit gives.
- Q5 (Gyre link, stated now): Gyre would borrow this model. Gyre's late twist wall (A', z_step) is a free number (v230, v247), so any
  closeness of z_q to a wall epoch earns no credit (no prior Gyre value). The link to the user's quark-horizon idea stays "same
  ingredients (QCD theta-vacuum, horizon size H)". No Gyre derivation is claimed, whatever Q1 gives.

## Recorded limits
Compressed CMB (not their full CMB-SPA); no perturbations (their sigma8 is not checked); Pantheon+ only (no DES-Dovekie); best fit and
delta chi2 only, no Bayesian evidence. Optimizer: Nelder-Mead from several starts, same as v275.
