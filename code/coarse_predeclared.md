# v260 pre-registration: does the noise of causal-set light average down over the many events a real wave covers?
Filed 10 Dec 2026 before any code was run. Follows v259 (window 5e-20 - 1e-19 m, set by comparing per-event noise with per-event
signal). No new literature read for this test.

## Question
v239 measured the noise of the smeared Benincasa-Dowker operator at ONE event. A wave of wavelength lambda occupies a spacetime
region holding ~ (lambda / grain)^4 events, and what matters physically is the operator's output averaged over that region. Nearby
events share most of their past light cones, so their noise is correlated. How fast does the region-averaged noise fall with the
number N of events averaged over?

## Expectation written before running
Most of the noise comes from events just inside each base point's past light cone. Two base points a few smoothing lengths apart
share only the events where their two cones cross (a thin set), so their noise should be nearly independent beyond ~ l_k. Expect
std(average) ~ N^(-gamma) with gamma close to 1/2 once windows exceed a few l_k; between 0.35 and 0.5 overall.

## Method (code/coarse.c, code/coarse_analyse.py)
- One Poisson sprinkling (density 1 per grain^4) of a slab: time in [-(T + L), 0], space a cube of side L + 2T.
- Base points: every sprinkled event inside the 4D cube time in [-L, 0], space in [-L/2, L/2]^3.
- At each base point x: B phi(x) = pref * (-phi(x) + eps * sum over y in x's past cone of coordinate depth <= T of f(n(x,y)) phi(y)),
  exactly v238/v239's operator (same f, same pref, same depth cut T), with n(x,y) the number of events strictly between y and x.
- Waves: rest wave e^{-imt} (m = 0.2) and the boosted wave with rapidity 2. Noise at x: eta(x) = Re[B phi(x) / phi(x)] minus its
  mean over all base points and sprinklings.
- Window averages: split the base cube into 4D sub-cubes of side w = 1, 2, 4, 8 (the whole cube); average eta over the events in
  each; std over windows and sprinklings. Fit std = C_w N^(-gamma) using the mean event count N per window.
- Settings: L = 8, T = 6, eps = 0.05 (main) and eps = 0.1 (check); 24 sprinklings each (more if time allows, decided before seeing
  results: none).

## Criteria
- G1 (main, rest wave, eps = 0.05): gamma >= 0.40 from the w = 2, 4, 8 points = PASS (noise averages down nearly independently).
  gamma < 0.25 = FAIL (noise strongly correlated; v259's window stands).
- G2 (robustness): the boosted wave and eps = 0.1 give gamma within 0.1 of G1's value.
- G3 (consequence): redo v259's lower edge with noise_avg = C eps^a T^b * N^(-gamma), C, a, b from v239, T = lambda,
  N = (lambda / l_P)^4 events in a lambda^4 region, signal (2 pi / lambda)^2, lambda = 30 m (LOFAR) and 1 km.
  TENSION RESOLVED if the required l_k falls below 1e-20 m (a factor 10 under the 1e-19 m collider line) for both wavelengths;
  TENSION STANDS otherwise.
- G4 (sanity): the w = 1 window-average std at eps = 0.05 should be within 30% of v239's per-event std times N^(-gamma)
  extrapolated; the per-event std (single base points) should be within 25% of v239's 0.50 at T = 6.

## Recorded limits
Flat spacetime; scalar field; one operator family; fitted power laws extrapolated ~30 decades; averaging the operator's output over
a region is the simplest coarse-graining, not derived from a full effective dynamics.
