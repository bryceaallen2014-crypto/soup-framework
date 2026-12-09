# T3: closing the bridge — 2D storage -> local settings on the sea -> decoded joint wave -> steered knots -> Bell — pre-declared (2026-12-08)
Chain (everything the knots do comes from the 2D sea's information):
 1 Storage: two knots' path bits (L/R) stored as logical bits of the [[5,1,3]] code on two patches of 5 balls (v127),
   linked state (|L L> + |R R>)/sqrt2 encoded across the 10 balls.
 2 Settings applied ONLY on each knot's own patch: knot 1's analyzer = the logical phase gate P(a) = (I + Z_L)/2 +
   e^{ia}(I - Z_L)/2 built from Z_L = ZZZZZ on patch 1; knot 2's likewise with b on patch 2.
 3 Read-out from the balls alone: joint amplitudes c_ij = <i_L j_L | sea state> (i, j in {L, R}).
 4 The decoded joint wave on the 2D layer: psi0(x1, x2) = sum c_ij phi_i(x1) phi_j(x2), phi_L / phi_R = the v126 packets;
   knots steered by psi (v126 code unchanged, 3000 pairs from |psi|^2).
T3a Read-out fidelity: decoded c_ij equal the intended (1, 0, 0, e^{i(a+b)})/sqrt2 to 1e-9 for all settings.
T3b Bell at the end of the chain: CHSH from steered knots >= 2.5 (settings a in {0, pi/2}, b in {pi/4, -pi/4}).
T3c No signalling at the end of the chain: for each a, knot 1's odds over the two b values differ by <= 0.039.
Expected: all PASS. Honest scope: steps 3-4 use the standard decoding map and the pilot-wave law (justified separately by v125's
superflow result); the test shows the pieces join into one working chain with settings acting only locally on the 2D sea.
It does not derive positions/packets from the sea or show that the sea is this code.
