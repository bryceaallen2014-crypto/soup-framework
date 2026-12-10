# v251 pre-registration: horizon (holographic) dark energy vs DESI DR2 + Planck + Pantheon+
Filed 10 Dec 2026 before any fit was run. Motivation: the user's question whether dark energy comes from the horizons (snowglobe
"glass"); earlier horizon attempts were noise-based and failed (v216, v217, v220). This is the smooth, deterministic version.

## Model (Li 2004)
rho_DE = 3 c^2 M_P^2 / L^2, L = future event horizon (a Int_t^inf dt/a). One parameter c > 0. With x = ln a:
Omega_DE' = Omega_DE [ (1 - Omega_DE)(1 + 2 sqrt(Omega_DE)/c) + Omega_r(x) ],  w_DE = -1/3 - 2 sqrt(Omega_DE)/(3c),
E^2 = (Omega_m a^-3 + Omega_r a^-4)/(1 - Omega_DE). Integrated back from Omega_DE(today) = 1 - Omega_m - Omega_r. Same data and
code as v220/v247 (cosmo.py). Note: not nested in LambdaCDM (no value of c gives w = -1 exactly).

## Criteria (delta chi2 = chi2_HDE - chi2_LCDM at the best c, all other parameters refitted)
- H1 (favoured): delta chi2 <= -3.84.
- H2 (excluded): delta chi2 >= +9.
- Between: inconclusive. Reported: best c, w today, whether w crosses -1, comparison with CPL (delta chi2 = -6.64).
