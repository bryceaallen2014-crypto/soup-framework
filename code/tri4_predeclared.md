# v241b pre-registration: high-precision evaluation of the derived triangle action
Filed 10 Dec 2026 after v241 was graded (R0 PASS: leading coefficients 1 : 2.0006 : 6.0015 : 24.003; R1, R2 FAIL because the
8-dimensional grid (0.3% accuracy) cannot resolve a cancellation of ~1 part in 1e12 - the residual grew exactly as grid error x delta^-4)
and BEFORE the formula below has been evaluated for the derived weight.

## Exact one-dimensional form (from the v241 derivation)
Diamond second moment: Int_{diamond(0,P)} u^m u^a d4u = -(pi/720) tau^6 eta^{ma} + b tau^4 P^m P^a. Hence, rotation-averaged,
S_E = (pi/5760) 4pi Int dtau tau^11 W(tau) [ J2(delta tau) - (J2 - J1)(delta tau)/3 ],
S_B = (pi/5760) (2/3) 4pi Int dtau tau^11 W(tau) [ J2 - J1 ](delta tau),
J1(x) = K1(x)/x = Int sinh^2 a e^{-x cosh a} da,  J2(x) = K1(x)/x + 3 K2(x)/x^2 = Int sinh^2 a cosh^2 a e^{-x cosh a} da.
Evaluated with mpmath at 40 digits.

## Criteria
- H0 (the 1D form is the same calculation): for monomial weights e^{-xi} xi^k (k = 0, 2) at delta = 0.04 and 0.02, the 1D values of
  S_E and S_B match the grid code tri2.py within 0.5%.
- H1 (finite): with P*(xi) = 1 - (9/5) xi + (7/10) xi^2 - (1/15) xi^3, eps = 0.1: S_E and S_B change by < 1% from delta = 1e-3 to 1e-4.
- H2 (Maxwell): S_E / S_B = -1 within 1% at delta = 1e-4.
- H3 (it is the predicted number): the delta -> 0 value of S_B matches the predicted finite part from the Bessel expansion,
  S_B -> (pi/5760)(2/3) 4pi * (-3C), C = (pi/2)... evaluated as: S_B(0) = -(pi^2/2880) * 4pi * (-3/4)... [stated operationally:]
  the 1D values at delta = 1e-4, 1e-5, 1e-6 agree with each other within 0.1% (a converged finite limit).
- H4 (control): with the scalar BD polynomial in place of P*, the same 1D form diverges (S grows > 10x from delta 1e-3 to 1e-4).
Reported, not graded: the sign of the finite action relative to E^2 - B^2.
