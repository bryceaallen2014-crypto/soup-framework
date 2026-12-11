# v311 pre-registration: EX2 kill test K1 - can a lagging, bunched medium push the expansion faster TODAY?
Filed 11 Dec 2026 (14:55 CST) before computing. User option 1 (design note problems/EX2_medium_bunching.md).

## Model (code/bunchsign.py)
Collapsed fraction (Press-Schechter): f(t) = erfc( 1.686 / (sqrt2 sigma0 D(t)) ), sigma0 = 5.69 (haloes above 1e8 Msun/h, the
old flagship's threshold), D = linear growth factor (LambdaCDM background Omega_m 0.31, h 0.677, D(today) = 1).
Lagged response: f_lag(t) = Int f(t') e^{-(t-t')/tau} dt' / tau. Mean pressure (virial theorem): p_DE(t) = -A f_lag''(t).
Energy: d rho_DE/dt = -3H (rho_DE + p_DE), rho_DE = 0 at z = 30; A fixed by rho_DE(today) = 0.69 rho_crit.
Then w0 = p_DE / rho_DE today does NOT depend on A: it is a prediction for each tau. tau scanned 0.1 - 20 Gyr.
## Criteria
- K1a (sign): some tau gives p_DE < 0 today (A > 0, i.e. the medium is dragged INTO clumps). Expectation: only for long tau
  (several Gyr), since f'' < 0 once collapse slows.
- K1b (equation of state): for such tau, w0 lies in [-1.3, -0.6] (a generous band around DESI's w0 ~ -0.75 and LambdaCDM's -1) AND
  rho_DE > 0 at all z <= 3 (no negative dark energy in the fitted range).
- Verdict: PASS if some tau meets K1a and K1b -> EX2 goes on to K2 (the fit). FAIL if none -> EX2 dies in this form.
- Reported: the tau range that passes; w0(tau); rho_DE(z)/rho_DE(0) at z = 0.5, 1, 2, 3 for passing tau; sensitivity to the mass
  threshold (sigma0 = 3 and 8).
## Recorded limits
Background held at LambdaCDM (consistency check, not a fit); flat-space virial theorem per cosmological cell; Press-Schechter
collapsed fraction; one amplitude A not derived.
