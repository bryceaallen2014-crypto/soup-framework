# One model, one barrier: the untying rim of a 720-deg knot inside the breathing medium, with and without stretch — pre-declared (2026-12-07)
DISCLOSURE found while setting this up (before computing): normalisation of K. In K/U = 20.46 (v84/v87 ring-flip sea),
K is the coefficient of cos (energy K(1 - cos x), small-angle K x^2/2). The v91 tether used Kt sin^2(x/2) = (Kt/2)(1 - cos x),
so its K is Kt/2, not Kt. v91 P3 and v109 computed B = (barrier/Kt) x 20.46; consistently it is (barrier/(Kt/2)) x 20.46
= 2 x that: the knot rim gives B = 20.0, not 10.0. Corrected, v109's closest combination gives a bias of
3.42e-5 x e^-20.0 = 7e-14 (about 2000x too LITTLE), and v110's "N ~ 40" target no longer applies. The earlier near-hit
rested on this factor of 2. Recorded now; v91 P3 / v109 / v110 / v111 / v112 follow-throughs are superseded by this test.
Single model (no stitching, no width definition): compact discrete sine-Gordon chain
  E = sum_i [ (K/a_i)(1 - cos(theta_{i+1} - theta_i)) + U a_i (1 - cos theta_i) ], K/U = 20.46 (U = 1 = the jiggle),
  200 grains, ends held at theta = 0 and 4 pi (a 720-deg knot = two twist units).
Untying one unit = a phase slip on one link (its difference passes pi). Barrier = minimum over links near the knot of
[E with that link's difference held at pi, all else relaxed] - [relaxed knot]. Exponent B = barrier / U.
Stretch (back-reaction), a_i = local grain spacing, set self-consistently a_i = 1 + c * e_i / K (e_i = local energy):
  c = 0 (no response), c = +1 (knot stretches the medium: Poynting / gravity-like), c = -1 (knot packs grains in).
O1 Scored: c = 0 gives B within 11.3-13.3 (the 12.3 needed with the per-knot twist bias 3.42e-5). Predicted FAIL (B ~ 20+).
O2 Report the shift in B from c = +1 and c = -1, and whether either brings B into 11.3-13.3 (reported, not scored).
