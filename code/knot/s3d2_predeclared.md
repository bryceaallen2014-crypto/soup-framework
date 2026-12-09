# v180 pre-registration: the soup's light holds a well-resolved 3D knot open (S3D variant 2 of 3), 2026-12-09 13:40
v179 failed because knots 4.5-9 grains wide cannot keep their twist on the grain grid. This tests the mechanism at a
resolved size; the 4.52-grain rule is dropped for this test.
Model: identical to v179 (knot/s3d.py energy: c2 = K/2 = 10.23 forward-difference stiffness, light term c4 central,
gap U = 1, edges fixed to vacuum, small-step Adam lr 0.005 with renormalisation), but c4/c2 = (16/1.40)^2 = 130.6
(pure-model rms radius 16 grains), grid 65^3 (half-width 32), starting profile scale 16 x 1.15. Up to 8000 steps,
stop when the energy changes by < 2e-6 per 250 steps. Diagnostics as v179 (Hopf charge by Fourier inversion).
Predictions (final state):
- Q1: stays tied: |Hopf charge| >= 0.9 (sign is an orientation convention).
- Q2: stays well resolved: rms radius >= 8 grains (the gap is expected to shrink it below 16).
- Q3: Derrick balance |E2 - E4 + 3 E0| / E < 3% (code check).
Verdict PASS if Q1, Q2, Q3 all hold. A start charge below 0.9 in magnitude is reported (under-resolution flag).
