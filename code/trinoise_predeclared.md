# v244 pre-registration: single-universe noise of the triangle (Maxwell) action, and the smoothing it demands
Filed 10 Dec 2026 before any code was run. Same method as v239 (light), applied to the v242 triangle action.

## Method
Sprinkled past cone of depth T (density 1), integer-count weight g(n') of v242 with nonlocality eps (smoothing length
l_k = eps^{-1/4} grains), unit constant magnetic field. Per setting 500 sprinklings: sigma = standard deviation of S_B; signal =
exact sharp-cut mean S_B(T, eps) from the 1D formula (v242). Scan A: eps = 0.8, 0.4, 0.2, 0.1 at T = 8. Scan B: T = 6, 8, 10, 12 at
eps = 0.2. Fit sigma/signal = C eps^a T^b.

## Criteria
- M1 (smoothing helps): a > 0 (noise-to-signal falls as the smoothing widens), with a measured to +-0.3 or better.
- M2 (consequence): with the fitted law, T set to the field's extent L = lambda and grain = Planck length, the smallest smoothing
  length for which noise <= signal for lambda = 500 nm and 1 m. KILL FLAG for single-universe electromagnetism from this action if
  that length exceeds 1e-19 m for either wavelength.
- M3 (comparison, graded): whether the triangle action needs MORE smoothing than light did in v239 (2.3e-23 m at 500 nm,
  1.2e-20 m at 1 m): record which is the binding constraint.
Reported: b.

## Recorded limits
Per-event noise compared with per-event signal (as v239) - coarse-graining over many events would reduce noise further, so the bound
is conservative. Constant field; one operator family; power law extrapolated ~30 decades; flat spacetime.
