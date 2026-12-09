# Replacing the static rule with a rate equation through the cooling — pre-declared (2026-12-07)
v115 used eta = bias x exp(-B) x (knots per photon), a static rule. Dynamic version (declared now):
 - After knots set (T_set = 3.93e17 GeV, v115), each knot attempts to untie at rate Gamma(T) = T exp(-B(T))
   (attempt frequency = the jiggle temperature T, natural units).
 - B(T): interpolated (log T, linear B) from the v115 scan and its set point; below the scan's lowest T, B = 17.8 (v113 rigid).
 - Radiation era: H = 1.66 sqrt(g*) T^2 / M_P, g* = 106.75, dt = -dT/(H T).
 - Fraction of knots that ever untie: P = 1 - exp(-I), I = integral from T_set down of Gamma/(H T) dT.
 - Each untying converts with the twist preference 3.42e-5 (v104); no washout (declared simplification).
 - eta = 3.42e-5 x P x (knots per photon at T_set = 2.466, v115).
R1 PASS if eta within x3 of 6.1e-10. Predicted FAIL, about 10-30x too much (same order as the static rule).
Also reported, not scored: eta with the attempt frequency x0.1 and x10.
