# v327 pre-registration: 2D-3D translation switching on when gravity weakens below a threshold (user's "reactor going critical")
Filed 11 Dec 2026 (18:05 CST) before fitting. User option 1 (18:00). Idea (17:59): dense matter held the medium together for ~9 Gyr;
once matter thinned past a critical point, translation at the 2D-3D boundary turned on and became self-sustaining.

## Model (code/gravthresh.py; data, likelihood, fitter as v283/v325/v326)
Translation per unit volume (the tension) switches on smoothly as the mean matter density falls below a threshold:
  rho_DE(z) = Ode0 S(z) / S(0),  S = 1 / (1 + (rho_m(z) / rho_th)^n),  rho_m(z) = rho_m0 (1 + z)^3,  rho_th = rho_m0 (1 + z_th)^3.
Two numbers: z_th (when the mean density crossed the threshold; scanned 0.1 - 6) and n (sharpness; 0.5 - 20). Large z_th -> LambdaCDM.
## Criteria
- T1: delta AIC (delta chi2 + 4) vs LambdaCDM <= -2. Expectation: uncertain; a monotone switch-on cannot make the bump at z ~ 0.5 that
  the particle-making rate does, but QCD-like switch-ons fit.
- T2 (reported): rank against v325/v326 (QCD -3.89, particle-making -3.61, 4 Dec model -2.92, constant tension + drain -0.52, frozen
  relic -0.09).
- Reported: z_th, n, the threshold density in units of today's critical density, rho_DE ratios at z = 0.5, 1, 2, 3, and w today.
- The void signature (local threshold -> faster void expansion) is the NEXT test, not graded here.
## Recorded limits
Background only; mean (not local) density sets the switch; energy bookkeeping as an effective fluid with w from the ratio's slope.
