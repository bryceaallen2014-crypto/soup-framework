# v243b pre-registration: wave response of the triangle action by exact small-frequency expansion
Filed 10 Dec 2026 after v243 failed (precision/regime) and before any of the computations below were run.

## Method
Expand the wave response in the frequency: S(w) = S0 + w^2 S2 + ... For a wave at rest the triangle phase average obeys
|T(phi1, phi2)|^2 = 1 + alpha (phi1^2 + phi2^2) + beta phi1 phi2 + O(phi^4), phi1 = w u0, phi2 = w P0 (alpha, beta from series).
S0 is the constant-field action (v241b: -10/pi for P*). S2 = Int dtau tau^13 W(tau) g2(delta tau) with g2 an exact boost integral
of polynomials (diamond integrated symbolically) against e^{-delta tau cosh a}, evaluated with mpmath at 30 digits.

## Prediction stated before running
Possible divergences of S2 carry the moments Int tau^7 W, tau^9 W, tau^11 W (zero for P*) and Int tau^13 W (not zero): so with
P*, S2 diverges only logarithmically in delta. At finite w the frequency replaces delta, giving S(w) = -10/pi + w^2 (A ln w + B):
massless photon, Maxwell strength, a mild log correction. The scalar BD cubic leaves power divergences.

## Criteria
- X1 (only a log): with P*, S2(delta) for delta = 1e-3, 1e-4, 1e-5, 1e-6 changes by the same amount per decade: the second
  differences are < 1% of the first differences.
- X2 (control): with the BD cubic, |S2| grows by > 100x per decade.
- X3 (series check): alpha and beta from the series agree with a direct numerical evaluation of |T|^2 at phi = 1e-3 to 1e-6.
Reported, not graded: the log coefficient A, and whether its sign and size are compatible with v243's direct values at w = 0.2, 0.4.

## Recorded limits
Second order in the frequency only; wave at rest (electric); averages only; flat spacetime.
