# v181 pre-registration: does the 2D layer (version 1) produce the size hierarchy? (R4), 2026-12-09 16:00
Layer rules: LAYER_MODEL.md v1 (spin 1 per grain, honeycomb, isotropic exchange from the half-swap gate).
Chain of estimates, fixed before computing:
- Exchange J = (pi/4) E_grain (first-order Floquet; E_grain = hbar c / a).
- Spin stiffness of the spin-1 honeycomb Heisenberg antiferromagnet: rho_s = 0.49 J (+/-10%): classical (3/4) J d^2 s^2
  reduced by the spin-wave factor for s = 1 (~0.85; the s = 1/2 honeycomb QMC value 0.1012 J, Jiang 2012, is 0.70 of
  classical; the s = 1 square-lattice value 0.869 J is 0.87 of classical), expressed in Jiang's normalisation.
- Spin-wave velocity c = 2.6 J a (+/-20%; the s = 1/2 honeycomb value 1.29 J a scaled with s).
- Temperature T = E_grain / (2 pi) (grain-scale local horizon).
- Correlation length (renormalised classical regime, Chakravarty-Halperin-Nelson):
  xi / a = (e/8) (c / (2 pi rho_s)) exp(2 pi rho_s / T).
Prediction: PASS if the band of log10(xi/a) allowed by the stated uncertainties overlaps 18.8-22.1 (proton to electron);
FAIL otherwise. FLAG: spin 1 was chosen after a glimpse (square lattice, full swap) suggested a near pass; a pass counts as weak.
