# Double slit for a breathing knot: wave pattern vs particle statistics — pre-declared (2026-12-08)
Medium: 2D grainy sine-Gordon (the v111 medium in 2D), K/U = 20.46, wave speed c = sqrt(K) = 4.52 grains/time.
Knot: a 2D breathing lump (oscillon) from a Gaussian bump (amplitude 4, radius 3 x sqrt(K)), settled 150 time units at rest
(setup probe: keeps ~74% of its energy over 400 time units), then kicked to v = 0.6 c along x (momentum field p = -v d theta/dx).
Its internal frequency omega is measured on the settled lump; de Broglie wavelength lambda = 2 pi c^2 / (gamma omega v).
Geometry (grains): 320 x 320, absorbing borders 20; start x = 70; wall at x = 160-161 (pinned: on-site strength 200)
with two slits of width 12 centred at y = 160 +- 30 (separation d = 60); screen line x = 280 (L = 119).
Predicted fringe spacing S = lambda L / d.
24 runs with the knot's transverse start y0 evenly spread over 160 +- 30; each run 140 time units.
Per run: (a) time-integrated energy crossing the screen line vs y (the wave pattern); (b) the knot's landing point:
the y of the peak of smoothed energy beyond x = 200 when that peak first reaches x >= 270, counted only if a compact lump
(>= 30% of the energy beyond x = 200 within radius 15 of the peak) exists ("particle detection").
I1 Report: fraction of runs with a particle detection.
I2 Quantum-like statistics: the histogram of landing y (bins 16 grains) shows >= 3 separated peaks with mean spacing
   within 30% of S. Predicted FAIL (a classical lump goes through one slit or breaks up; no Born-rule statistics).
I3 Wave pattern: the run-averaged screen energy profile shows >= 3 separated peaks with mean spacing within 30% of S.
   Expected PASS: in a Lorentz-invariant medium the moving knot's own field carries the de Broglie phase.
Duality as in quantum mechanics would need I2 to PASS (particles landing according to the I3 wave pattern).
