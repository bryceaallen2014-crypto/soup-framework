# v241 pre-registration: a DERIVED triangle weight that should give Maxwell's action on random spacetime events
Filed 10 Dec 2026 before the cold test below was run.

## Disclosures
- v240's first numbers (tri.py) were wrong: the angle grid could not resolve jointly boosted triangles. Corrected integration
  (tri2.py, grid-converged to 0.3%) gives the same verdict, more cleanly: both weights diverge as delta^-4 (x16 per halving), E/B = +1.
- Derivation (only S_E + S_B for monomials was looked at; no ratio, no corrected-code run of the new weight).

## Derivation
Integrating out the middle event y over the interval between x and z (P = z - x): Phi = (1/2) F_mn u^m P^n, and the diamond's
second moment is a tau^6 eta + b tau^4 P P; the PP part drops (F antisymmetric). So
<S> = Int d4P e^{-delta P0} K(tau) (F P)^2,  K(tau) = const * tau^6 W(tau),  (F P)^2 = F_ma P^a F^m_b P^b.
This is a Benincasa-Dowker-type average of the QUADRATIC function (F P)^2. With rest damping, the P integral expands in Bessel
functions: divergences delta^-4, delta^-2, ln delta multiply Int tau K, Int tau^3 K, Int tau^5 K. All three must vanish. (The scalar BD
polynomial satisfies exactly these for its own kernel; for triangles the extra tau^6 shifts them.) With W = e^{-xi} P(xi),
xi = eps pi tau^4 / 24, P = 1 + c1 xi + c2 xi^2 + c3 xi^3, the conditions are sum c_k Gamma(k + s) = 0 for s = 2, 2.5, 3, giving
P*(xi) = 1 - (9/5) xi + (7/10) xi^2 - (1/15) xi^3.  (The BD polynomial gives -1 for s = 2: the source of v240's divergence.)
If the conditions hold, the finite remainder is (pi/2) (Int tau^5 K ln tau) F_ma F^ma: Maxwell's structure, so S_E / S_B = -1.

## Cold tests (corrected code tri2.py, weight P*)
- R0 (derivation check): for monomial weights e^{-xi} xi^k, k = 0..3, the leading delta^-4 coefficients are in ratio
  Gamma(k+2)/Gamma(2) = 1 : 2 : 6 : 24 within 5% (estimated from delta = 0.01 and 0.005).
- R1 (finite): with P*, eps = 0.1: S_E and S_B change by < 2% from delta = 0.01 to 0.005.
- R2 (Maxwell): S_E / S_B = -1 within 2% at delta = 0.005.
- R3 (scale-free): R1 and R2 also hold at eps = 0.05.
Reported, not graded: the sign of the finite action relative to E^2 - B^2.

## Recorded limits
Constant field (Maxwell term only, no momentum dependence); small-angle action; averages only (no single-sprinkling noise);
weights depend on n(x,z) only; flat spacetime. Realising P* as a weight on integer counts (as BD's f(n) realises its kernel) is
assumed possible, not shown.
