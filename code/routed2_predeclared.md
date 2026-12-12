# v342 routed2 — resolution check of v341: does interior-routed sharing reach the flat ball in larger balls?

Pre-registered 12 Dec 2026 (00:15), before computing. Identical method and definitions to v341 (code/routed.py: Poisson grains,
density 1, symmetrised 6-NN, boundary shell r > R - 1, min-cut, caps by solid angle, I normalised by S_half). Only R changes:
R = 16 and R = 20, 2 realisations each. Flatness of the interior remains an input.

## Criteria (R = 20) - same as v341
- W1: I(0.15)/S_half <= 0.02.
- W2: I(0.40)/S_half within 20% of 1.142 AND I(0.35)/S_half within 30% of 0.695.
- W3: first f with I/S_half > 0.05 in 0.25-0.30.
- PASS if W1, W2, W3. Reported: the trend of I(0.40)/S_half over R = 8, 10, 12 (v341), 16, 20 and a fit a + b/R (extrapolation
  reported only, not scored).
No criterion will be changed after computing.
