# v335 tension — DE6-T1: the size of dark energy from the ledger's own numbers

Pre-registered 11 Dec 2026, before computing. Design: problems/DE6_tension_from_ledger.md.

## Target
rho_Lambda c^2 = Omega_Lambda x 3 H0^2 c^2 / (8 pi G), Planck 2018 (H0 67.4, Omega_Lambda 0.685). Planck energy density
rho_P = E_P / l_P^3. Ledger: cell area a = 4 ln 3 l_P^2 (area step), cell spacing d = 2.096 l_P, three states per cell
(uniform-trit variance 2/3). Smoothing window l_s = 1.18e-21 to 1e-19 m (v314). No other inputs; nothing fitted.

## Route 2 (exponential suppression)
rho = (E_P / a) x (1 / l_s) x 3^(-n): Planck tension per cell, local horizons with area per volume 1/l_s, each cell contributing with
probability 3^(-n). n_needed = log3(rho_0 / rho_Lambda), at both window ends. Candidate geometric n, fixed now:
 (a) cells across l_s, l_s/d; (b) cells on an l_s patch, (l_s/d)^2; (c) trits to address one cell of an l_s patch, log3((l_s/d)^2);
 (d) same in 3D, log3((l_s/d)^3); (e) same in a 4D causal diamond, log3((l_s/l_P)^4); (f) cells on a proton-size knot (0.84e-15 m),
 log3(4 pi r_p^2 / a); (g) cells on today's Hubble horizon, log3(4 pi (c/H0)^2 / a) [drifts with time: flagged].
 A candidate hits if |n - n_needed| <= 1 (factor 3).

## Route 3 (square-root imbalance of a horizon's trits, frozen at radius R)
rho = sqrt(2/3) x sqrt(4 pi R^2 / a) x E_P / (4 pi R^3 / 3). Candidate R, fixed now: l_s (both ends); proton radius; BBN horizon
(2 c t, t = 1 s); horizon at recombination (c / H(z = 1090)); today's Hubble radius c/H0 [drifts: flagged, v313 killed the
drifting version].

## Criteria
- PASS: a candidate NOT flagged as drifting gives rho_Lambda within a factor 2 (route 3) or a route-2 hit.
- PARTIAL: any candidate (flagged or not) within 1e+-3 of rho_Lambda.
- FAIL: nothing within 1e+-10.
- Reported: every candidate's log10(rho / rho_Lambda); the R route 3 would need.
No criterion will be changed after computing.
