# v343 curvsel — does the sponge horizon itself choose the interior's curvature?

Pre-registered 12 Dec 2026 (00:30), before computing. Removes v341-v342's circularity (flat interior was an input).

## Interior family (one parameter, conformally flat ball, boundary at r = 1)
metric ds = Omega(r) |dx|, Omega = 1 / (1 + kappa r^2). kappa = 0 flat; kappa > 0 a round 3-sphere patch (closed, positive
curvature); kappa < 0 hyperbolic (open, negative curvature; kappa -> -1 is the Poincare ball). Grid kappa = -0.9 ... 3.0.
RT rule: a region's information = area (in this metric) of the minimal surface anchored on its edge. Minimal surfaces are found
numerically as axisymmetric profiles (single cap: surface from the cap circle to the axis; two opposite caps: the smaller of two
caps' surfaces or a connecting tube). Shapes are normalised by S_half (the cap f = 1/2), so no amplitude is fitted.
Validity check: at kappa = 0 the code must reproduce the flat disk (pi sin^2 theta) and the catenoid values of flat_twocap.py within 2%.

## Data (the sponge, measured before this test; v338, N = 3200, code/twocap.json)
Single caps S(f)/S_half, f = 0.1, 0.2, 0.3, 0.4; two opposite caps I(f)/S_half, f = 0.30, 0.35, 0.40, 0.45 (below the switch-on is
excluded: it is the known non-geometric leak, v339-v340). Assumed error 5% of each value (stated in advance).

## Criteria
chi2(kappa) over the 8 points; best fit kappa*, interval where chi2 - chi2_min <= 1.
- FLAT SELECTED (PASS for "the sponge chooses flat space"): |kappa*| <= 0.15 and kappa = 0 inside the interval.
- CURVED SELECTED: kappa = 0 outside chi2 - chi2_min <= 4. Sign reported: kappa < 0 = open (agrees with Gyre's prediction 5),
  kappa > 0 = closed (disagrees with prediction 5).
- otherwise INCONCLUSIVE. Also reported: chi2_min per point (does any member of the family fit at all?).
No criterion will be changed after computing.
