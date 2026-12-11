# v285 pre-registration: why does the QCD dark-energy switch turn on at z ~ 0.7? (paper check + two zero-parameter switches)
Filed 10 Dec 2026 (20:00 CST) before computing. Thread: fork DE3 adopted (v284); the switch beta(z) (z_q, dz_q) is two fitted inputs.

## Paper stage (literature read, disclosed)
- arXiv 2606.20036 (fits): beta is a phenomenological suppression factor; the authors say they cannot compute it; the turn-on redshift
  comes from the data; no acceleration-onset, horizon or temperature argument is given.
- arXiv 2506.14182 (model): beta implements the ADIABATIC CONDITION |Hdot|/H << Hbar (marginal today, strongly violated at z >~ 1).
  The only explicit suppression form is from the 2D Schwinger model (their eq. 14): a factor 1/(1 + |Hdot|/(H Hbar)); not derived in 4D QCD.
- Conclusion of the paper stage: neither QCD paper fixes z_q. Two zero-parameter candidates follow from the stated physics:
  S1 (Schwinger form, the authors' own factor):      beta = 1 / (1 + eps H / Hbar),         eps = -Hdot/H^2
  S2 (de Sitter-ness: suppression vanishes as eps -> 0, total in matter era):  beta = max(0, 1 - 2 eps / 3)
  Both tend to 1 in the de Sitter future (eps -> 0, H -> Hbar), as the logistic does. Neither has a free parameter: Hbar is fixed by
  flatness, as in v283. Same parameter count as LambdaCDM (h, omega_b, omega_c).
  Coincidence noted, not counted: the logistic z_q (0.78, band ~0.45-0.93) is near the acceleration onset (q = 0, z_acc ~ 0.6-0.7 in
  LambdaCDM). P1 below records the computed z_acc only as context.

## Implementation
E^2 = X + b E beta, beta = beta(eps, E/b), eps = -(d ln E / d ln a) - self-consistent; solved by damped fixed-point iteration on the
v283 grid (start beta = 1; stop when max |delta beta| < 1e-9). b = (1 - Om - Or)/beta(0) re-solved each iteration. Fit with cosmo.py
(compressed Planck, DESI DR2 BAO, Pantheon+). Variant budget for DE3: S1 and S2 use 2 of 3.

## Criteria
- S1, S2 each: zero extra parameters, so delta AIC = delta chi2 vs LambdaCDM (1402.114).
  DERIVED SWITCH WORKS (PASS) if delta chi2 <= -4; EXCLUDED if delta chi2 >= +9; otherwise INCONCLUSIVE. Also report the gap to the
  logistic (v283, -7.89) and the effective z_q (redshift where beta falls to half its today value), w0, phantom crossing, and
  rho_DE(3)/rho_DE(0) against prediction 7 (0.28, band 0.21-0.44; K1 line 0.59 at z = 2.5).
- Expectations: S1 does NOT fade (beta ~ Hbar/(eps H) early gives rho_DE -> (2/3) Hbar^2, close to constant); dark energy grows mildly
  toward today (w <~ -1), delta chi2 >= -2 (no improvement), and it would contradict prediction 7's fading.
  S2 fades (beta -> 0 in the matter era) much like the logistic; delta chi2 between -8 and +2.
- If S2 passes: prediction 7 becomes zero-parameter (z_q, dz_q no longer inputs) and the switch is "turns on with acceleration".
  If both fail: z_q, dz_q stay inputs; the adiabatic-condition reading is recorded as not fixing them at this level.
- P1 (context only): z_acc of the LambdaCDM and v283 best fits.

## Recorded limits
S1 is a 2D-model form transplanted to 4D (the authors' own caveat); S2 is a natural-form guess, not derived from QCD. Compressed CMB;
no perturbations; a fixed-point solution is assumed unique (checked by restarting from beta = 0.5).
