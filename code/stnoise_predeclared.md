# v239 pre-registration: single-universe noise of light on random spacetime events, and what it demands
Filed 10 Dec 2026 before any code was run. Follows v238d (the AVERAGE operator is exactly Lorentz invariant).

## Question
A real universe is ONE sprinkling. v238 found per-sprinkling noise ~15x the signal. How does that noise scale with the smoothing
(epsilon; nonlocality length l_k = eps^{-1/4} grains) and with the size of the region a wave occupies, and what smoothing does
real light then require?

## Expectation written before running (rough argument)
Events just inside the past light cone (interval volume < 1/eps) all carry weight f ~ 1. Their number in a region of depth T is
~ pi tau0^2 T^2 with tau0 = (24/(pi eps))^{1/4}. Adding as random phases: std(B phi) ~ pref * eps * sqrt(that) ~ eps^{1.25} T.

## Method
Same sprinkler and operator as v238 (stlight.c, now with eps as an argument); rest wave e^{-imt}, m = 0.2; standard deviation of
Re B over 300 sprinklings per setting. Scan A: eps = 0.2, 0.1, 0.05, 0.025 at T = 8. Scan B: T = 6, 8, 10, 12 at eps = 0.05.
Log-log fits std = C eps^a (A) and std = C' T^b (B).

## Criteria
- N1: a = 1.25 +- 0.25. N2: b = 1.0 +- 0.25. (Pass = the near-cone noise picture is right.)
- N3 (consequence, computed from the fitted law std = C eps^a T^b with T set to the wave's length L = lambda, grain = Planck length):
  the smallest l_k for which noise <= the wave's own term (2 pi / lambda)^2, for visible light (lambda = 500 nm) and radio
  (lambda = 1 m). KILL FLAG for single-universe light in this operator if the required l_k exceeds 1e-19 m (roughly the shortest
  length colliders have probed) for either wavelength.

## Recorded limits
One operator family (smeared Benincasa-Dowker); scalar field; flat spacetime; extrapolation of a fitted power law over ~30 decades.
