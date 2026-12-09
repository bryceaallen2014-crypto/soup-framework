# Cosmic birefringence from one full twist — derivation, assumptions, kill conditions (2026-12-07)
Status: the value was registered 2026-12-06 (twiststrain, SHA 4f2c6691) AFTER the measured range (0.2-0.4 deg) was known. Not blind.
Its strength is that it has no free parameter.

## Derivation
D1 Medium twist as a theta-angle. The medium's twist phase theta couples to electromagnetism through the standard topological term
   L = (alpha/8pi) theta F Ftilde. (Same normalisation as the QCD/axion theta term; for a hypercharge twist the photon inherits it
   exactly: g'^2 cos^2(theta_W) = e^2, so the coefficient is alpha/8pi with no leftover factor.)
D2 A slowly changing theta splits the two circular polarisations (mode equation A_pm'' + (k^2 -/+ (alpha/pi) theta' k) A_pm = 0),
   rotating linear polarisation by beta = alpha * Delta theta / (4 pi), independent of frequency.
D3 Physical input (the one assumption that sets the number): between recombination and today the free medium's theta changes by
   exactly one full turn, Delta theta = 2 pi. Reason: theta is an angle (periodic in 2 pi); the smallest topologically distinct
   change is one full winding, released as knots untie (helicity conserved, pushed outward: release, SHA c51de78a).
D4 Result: beta = alpha/2 rad = 0.20905 deg, using alpha(0) = 1/137.036 (CMB photons are low-energy; no running).
D5 Sign: positive (clockwise on the sky in the Minami-Komatsu convention), from the chain in sign_predeclared.md C1-C5 with the
   'release in the same sense as tying' rule; independently re-derived (sign_check_independent.md, ~80% confidence).

## Assumptions that could be wrong (each changes the number)
A1 Which sector is twisted. If an SU(2) twist of 2 pi ALSO reaches the photon (it enters with g^2 sin^2 theta_W = e^2), beta doubles
   to 0.418 deg. Registered choice: one full turn in total for the photon's combination -> 0.209 deg. (0.418 deg is NOT a fallback.)
A2 Exactly one turn. Delta theta = 2 pi (not 4 pi, not a fraction). A fraction would need a reason the model does not have.
A3 All of the turn happens after recombination (release history makes reionisation/recombination ratio 0.999: release, R2).

## Kill conditions (any one falsifies the prediction)
K1 Value: |beta| measured with total uncertainty sigma and found outside 0.209 +/- 3 sigma once sigma <= 0.03 deg
   (expected from Simons Observatory / LiteBIRD-class data with solved calibration).
K2 Sign: beta < 0 at > 3 sigma.
K3 Frequency dependence: any significant variation of beta with frequency (a Faraday-like or foreground origin would show this;
   a twist of the medium cannot).
K4 Direction dependence: an isotropic signal is predicted; a large uniform anisotropic component (beyond the small structure-
   correlated piece of release R3) falsifies. Current ACT DR6: A_CB = 0.05 +/- 0.06 (consistent).
K5 Time dependence: no oscillation of beta over months to years (unlike light-axion models). A detected oscillation falsifies.
K6 Scale dependence: reionisation-era and recombination-era angles must agree within 1% (release R2: ratio 0.999).

## Link to the weak force's handedness (sign consistency)
W1 The Standard Model's weak force is left-handed (input). Through the electroweak anomaly, a hypermagnetic field of POSITIVE
   helicity produces matter rather than antimatter (Kamada-Long), given that handedness.
W2 The model's tying twist is the one that amplified positive helicity (sign C1-C2); the same twist, released, gives beta > 0.
W3 Therefore sign(beta) = (weak handedness) x (matter, not antimatter). In a CP-mirror universe (right-handed weak force made of
   antimatter) the model predicts beta < 0. This is a consistency relation, not an independent derivation; the 2D Haldane toy
   (handed, SHA 54c08235) shows the mechanism (twist sign sets boundary handedness) but not the 4D sign.
# rounding corrected 0.20906 -> 0.20905 (alpha/2 rad = 0.209054 deg); rehashed
