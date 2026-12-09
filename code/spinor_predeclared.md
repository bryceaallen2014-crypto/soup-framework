# v148 pre-registration: the gate layer as a SPINOR superfluid (out-of-sample test of rules found after v147)
Disclosure: both rules below were derived/noticed AFTER seeing v147 data; this test uses new conditions only.
Rule A (spin current, Pauli/Gordon): for a spin-polarized packet with density ~exp(-r^2/s^2), the spin part of v = J/rho
gives circulation Gamma_spin(r) = 2*pi*r^2/(m*s^2) (counter-clockwise for the (1,i) spinor).
Rule B (ordinary flow): spin part is the same for +n and -n (same density), so [Gamma(+1) - Gamma(-1)]/2 = 2*pi/m (the h/m packet).
Same measurement code as v147 (vortex.py), parameterized. m from free dispersion theory: theta 0.15 -> 0.3112, theta 0.3 -> 0.6851.
New conditions: (theta, s) in {(0.15,18), (0.15,32), (0.3,18), (0.3,32)}; grid N=128 (N=160 for s=32); radii r = 0.6 s and 0.8 s.
S1: n=0 control Gamma within 15% of 2*pi*r^2/(m s^2) at both radii, all four conditions.
S2: [Gamma(+1)-Gamma(-1)]/2 within 10% of 2*pi/m at both radii, all four conditions.
S3: S2 value differs between theta 0.15 and 0.3 by the mass ratio: ratio of S2 values (0.15/0.3) within 10% of 0.6851/0.3112 = 2.201 (at r=0.8s, both s).
PASS = S1-S3. Recorded either way.
