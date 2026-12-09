# Pre-declared test: throat with a field that absorbs the twist (2026-12-04, before computing)
Medium: unit field n (fixed length, stiffness v^2) plus a gauge field A (coupling g) that can rotate n, so the stiffness
term becomes |D n|^2 with D = d + g A x. The unrotated part is the electromagnetic field ('t Hooft's definition).
Throat: n radial (hedgehog), A = (1 - K(r)) x angular / (g r). Energy, x = g v r:
   E = (4 pi v / g) * I,  I = integral_0^inf [ K'^2 + (1 - K^2)^2 / (2 x^2) + K^2 ] dx,  K(0) = 1, K(inf) = 0.
   (K = 1 everywhere = no absorption: the integrand -> 1, energy grows linearly = failure T2 of the previous test.)
G1 Finite energy: I converges as the outer radius grows.  PASS if I changes < 0.1% between x_max = 15 and 30.
G2 Charge stays exactly one unit: far-field flux fraction (1 - K^2) -> 1.  PASS if within 0.1% at x = 10.
G3 Mass: the throat mass is fixed by the medium scale v. Assign the throat's charge to the electron via electric-magnetic
   duality, so the dual coupling gives m = I * v * e (e = sqrt(4 pi alpha) = 0.3028). Only framework scales allowed:
   v = 2.28 meV (free medium) or v = 246.22 GeV (tied medium = Higgs, per the Higgs section).
   PASS if either gives the electron mass 0.511 MeV within 20%.
