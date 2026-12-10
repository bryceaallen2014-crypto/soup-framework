# v243 pre-registration: wave response of the derived triangle action (is the photon massless, with Maxwell's strength?)
Filed 10 Dec 2026 before any code was run.

## Setup
Plane wave at rest, A_i = a_i e^{-i w t} (pure electric field, amplitude w). By Stokes, each triangle's holonomy is the field
flux: Phi = (1/2) f_mn u^m P^n * T(phi1, phi2), with the triangle phase average
T = 2[phi2 (e^{-i phi1} - 1) - phi1 (e^{-i phi2} - 1)] / [phi1 phi2 (phi1 - phi2)],  phi1 = w u0, phi2 = w P0 (|T| -> 1 as w -> 0).
Averaged action per unit field^2: S(w, delta) = (1/w^2) Int d4P e^{-delta P0} W(tau) Int_diamond d4u (1/8) <|f(u,P)|^2> |T|^2, reduced
in P's rest frame to 5 dimensions (tau, boost a, and the diamond coordinates s, rho, cos theta; |u0 P - P0 u|^2 = tau^2 rho^2
(cos^2 th + cosh^2 a sin^2 th)). Weights as v241: P* (derived) and the scalar BD cubic (control); eps = 0.1. C code, Gauss rules,
boost grid fine enough to follow the phase (step <= 0.3 rad).
Argument (stated before running): at w > 0 the phase average falls as 1/(phi1 phi2) for strongly boosted triangles, so the
frequency acts as the cut-off; P*'s three moment conditions remove what remains, and the limit w -> 0 is the constant-field value.

## Criteria
- W0 (code check): at w = 1e-6, delta = 0.04, each monomial weight e^{-xi} xi^k (k = 0..3) matches the constant-field 1D form
  (tri4.py, S_E) within 0.5%.
- W1 (finite waves): with P*, for w = 0.1, 0.2, 0.4: S changes by < 2% from delta = 0.02 to 0.01.
- W2 (massless, Maxwell strength): S(w) at delta = 0.01 for w = 0.1, 0.2, 0.4, fitted as A + B w^2 + C w^2 ln w, gives
  A = -10/pi within 10%.
- W3 (control): the BD cubic at w = 0.2 changes by > 20% from delta = 0.02 to 0.01.

## Recorded limits
Wave at rest only (electric part; the magnetic and boosted parts follow by covariance, shown for the light operator in v238d, not
re-tested here); small-angle action; averages only; flat spacetime.
