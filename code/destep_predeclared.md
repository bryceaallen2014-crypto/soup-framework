# v247 pre-registration: a vacuum-energy step at the bubble wall vs DESI DR2 + Planck + Pantheon+
Filed 10 Dec 2026 before any fit was run. Follows v246 (reading A'': one nucleated bubble containing us, cf. Kaloper DEDE).

## Model (light-cone step, direction-averaged)
Inside the bubble the vacuum energy is lower (DEDE discharges flux), so along our past light cone dark energy is
rho_DE(z) = rho_in for z < z_w and rho_in (1 + D) for z > z_w (D > 0 means the outside vacuum is higher). Distances are integrated
along the line of sight with this E(z). Two extra parameters: z_w in [0.1, 3], D in [-0.9, 3]. Same data and code as v220
(cosmo.py: DESI DR2 BAO, Planck compressed CMB, Pantheon+). Profile over z_w on a grid of 30 values; refit h, omega_b, omega_c, D.

## Predictions (stated before fitting)
Gyre/DEDE sign: D > 0. Bubble geometry (v246): z_w most likely in 0.8-2.0.

## Criteria
- S1 (does a step help?): best step chi2 improves on LambdaCDM by >= 6.2 (two extra parameters, 95%).
- S2 (right sign and place): the best fit has D > 0 and z_w in [0.8, 2.0].
- S3 (bound if not): if S1 fails, report the 95% upper bound on |D| for z_w in [0.8, 2.0] (delta chi2 = 3.84 profile in D).
- Comparison reported: CPL (w0, wa) improvement from v220 baselines (6.64).

## Recorded limits
Direction-averaged: the real bubble is off-centre, so the step redshift varies across the sky (v246) and supernovae would show a
direction-dependent Hubble diagram - not modelled here. Sharp step smoothed over dz = 0.02. Energy bookkeeping of the wall ignored.
