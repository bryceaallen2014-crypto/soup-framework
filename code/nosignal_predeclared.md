# T1: are the throats non-traversable? No-signalling check for linked knots — pre-declared (2026-12-08)
Bridge design (ER = EPR picture): linked knots share a throat through the 2D layer; individual knot paths may depend on the
distant setting (v126: 4.8% flips), but knot 1's OUTCOME ODDS must not depend on knot 2's setting, or the model allows
faster-than-light signalling.
Setup: exactly the v126 linked-knot simulation (grid, splitter calibration, 3000 pairs from |psi|^2, same code), knot 1
setting a in {0, pi/2}; knot 2 setting b in {pi/4, -pi/4, 0, pi/2}. Record P(knot 1 ends on the + side).
N1 From the wave itself (|psi|^2 on the grid): for each a, max over b of |P(b) - P(b')| < 1e-6.
N2 From the steered knots (trajectories): for each a, all four P(b) agree within 3 standard errors of a difference
   (sigma_diff = sqrt(2 x 0.25 / 3000) = 0.0129 -> |dP| <= 0.039).
N3 (already measured, v126): individual knot-1 outcomes do depend on b (4.8% flipped) - the hidden-level link exists.
PASS for T1 = N1 and N2. Expected PASS (quantum mechanics guarantees N1; equivariance should carry it to N2).
If N2 fails while N1 passes, it is a numerical problem of the trajectory code, not signalling.
