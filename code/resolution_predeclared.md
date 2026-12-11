# v297 pre-registration: could Gyre's "resolution" (grain spacing, smoothing length) change over cosmic time? (user image)
Filed 10 Dec 2026 (23:00 CST) before computing. Option 3. Image: the world starts low-res (triangles) and sharpens.

## Why not photon timing or image blurring (stated now)
Gyre's averaged light operator is frame independent (v238d); its smoothing correction is a Lorentz-invariant higher-derivative term
(v261), which gives no energy-dependent speed and no foam blurring. Time-of-flight and image-sharpness tests do not constrain it.

## The handles Gyre itself fixes
- Grain spacing l sets Newton's G (branch H: cell area 4 ln 3 l_P^2 per trit, S = A/4G): G proportional to l^2.
- Smoothing length l_k sets alpha: alpha = 12.5 eps^3 / beta, eps = (grain / l_k)^4 -> alpha proportional to (l/l_k)^12 (beta fixed).
Model: l proportional to (1+z)^n, l_k proportional to (1+z)^m ("lower resolution in the past": n, m > 0).
Then G proportional to (1+z)^(2n), alpha proportional to (1+z)^(12(n-m)).
## Data (read before filing)
LLR Gdot/G = (7.1 +- 7.6)e-14 /yr (68%; Hofmann & Mueller 2018) -> 95% band [-8.1e-14, 2.23e-13] /yr.
BBN G_BBN/G0 = 0.99 +0.06 -0.05 (2 sigma; Alvey et al. 2020), at 1+z = 4.3e8 (T ~ 0.1 MeV).
ESPRESSO HE 0515-4414, z = 1.15: dalpha/alpha = 1.3 +- 1.3 (stat) +- 0.4 (sys) ppm -> 2 sigma [-1.4, 4.0] ppm.
Atomic clocks (Al+/Hg+): alphadot/alpha = (-1.6 +- 2.3)e-17 /yr -> 2 sigma [-6.2e-17, 3.0e-17].
H0 = 68 km/s/Mpc = 6.95e-11 /yr. Today d ln(1+z)/dt = -H0.
## Criteria (computed in code/resolution.py)
- T1: bound on n from LLR (Gdot/G = -2n H0) and from BBN (2n ln(4.3e8)); report the tighter and how much l could have changed since
  BBN, recombination (1+z = 1100) and z = 1.
- T2: bound on n - m from ESPRESSO (12 (n - m) ln 2.15) and atomic clocks (-12 (n - m) H0).
- T3 verdict: "resolution improving over time" is ALLOWED only if it finished before BBN (first minutes) - expectation: |n| <~ 2e-3,
  |n - m| <~ 1e-7, so l changed by < ~1% since recombination and l/l_k by < ~1e-6 since z ~ 1.
- T4 (conditional prediction, Gyre-specific, stated now): if l drifts while l_k stays fixed, alpha and G drift together with
  dalpha/alpha = 6 dG/G. A future detection of both with a different ratio (beta fixed) would contradict that branch. Recorded only.
## Recorded limits
beta assumed fixed (a compensating beta drift is not excluded); power-law drift only; G-l and alpha-l_k relations as in V5 (toy level).
