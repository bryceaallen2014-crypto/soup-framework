# v328 pre-registration: gravity-threshold switch-on that OVERSHOOTS and SETTLES (reactor going critical, then settling)
Filed 11 Dec 2026 (18:12 CST) before fitting. User option 1 (18:07) after v327 (switch-on alone: delta AIC +0.70).

## Model (code/overshoot.py; data, likelihood, fitter as v283/v325-v327)
Drive: the v327 threshold switch S(z) = 1/(1 + (rho_m/rho_th)^n) with n fixed at 2 (smooth; not tuned to v327's fit), free z_th.
Response: the tension y follows the drive like a damped spring (a reactor's power overshooting then settling):
  d^2y/dt^2 + 2 zeta w dy/dt + w^2 (y - S) = 0,  w = 2 pi / T,  y = dy/dt = 0 at z = 30;
  rho_DE(z) = Ode0 y(z)/y(0). t(z) from a fixed LambdaCDM background (shape only, as v310). Three extra numbers: z_th (0.1-6),
  period T (1-40 Gyr), damping ratio zeta (0.05-3). Overshoot happens for zeta < 1.
## Criteria
- O1: delta AIC (delta chi2 + 6) vs LambdaCDM <= -2, i.e. delta chi2 <= -8. Expectation: FAIL (three numbers are expensive; QCD
  reaches -7.89 with two).
- O2 (reported): best z_th, T, zeta; whether the best fit overshoots (peak in rho_DE above today's at some z); rho_DE ratios at
  z = 0.5, 1, 2, 3; ranking against v325-v327.
## Recorded limits
Background only; t(z) fixed; the spring is a phenomenological stand-in for "settling", not derived.
