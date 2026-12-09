# Saddle / inflection-point inflation for the soup - pre-declared (2026-12-06)
Picture: before tying, the untied medium rests on a nearly flat ledge (an inflection point of its potential); inflation ends when it rolls off and ties.
Potential near the ledge: V = V0 [1 + a (phi-phi0) + (b/6)(phi-phi0)^3]  (a: residual slope, b: curvature-change). Standard slow-roll results:
   n_s = 1 - 4 x cot(N* x),  running alpha_s = -4 x^2 / sin^2(N* x),  x = sqrt(a b /2) * M^2 (dimensionless), total e-folds ~ pi/x.
Inputs from bits.json: V^(1/4) = 1.04e9 GeV, N* = 40.0 (range 38.6-40.2). Planck: n_s = 0.9649 +- 0.0042, alpha_s = -0.0045 +- 0.0067.
P1 (fit, not a test) choose x so n_s = 0.9649 at N* = 40.
P2 PASS if the implied running alpha_s is within 2 sigma of Planck.
P3 PASS if the total ledge length pi/x >= N* (inflation lasts long enough) - consistency.
P4 Registered: alpha_s value; r = 16 eps from A_s = V/(24 pi^2 eps M^4); pure-inflection limit (a=0) gives n_s = 1-4/N* -> reported.
