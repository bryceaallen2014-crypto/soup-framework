# Can a 2D bit layer hold a JOINT wave for linked knots? A holographic-code test — pre-declared (2026-12-08)
v126 left one structural question: a fluid in ordinary space steers single knots, but entanglement needs the layer to store a
joint state. Candidate mechanism (holographic error-correcting codes, as in AdS/CFT toy models): the 2D sea's balls are
boundary bits; each knot is a "logical" bit encoded across a patch of balls; the joint (entangled) state of knots lives in
the balls' collective state, not in any single ball. Tiny concrete instance (numpy, exact):
 - Each knot = the [[5,1,3]] perfect code: 1 logical bit spread over 5 balls (stabilisers XZZXI and its cyclic shifts;
   logical X = XXXXX, logical Z = ZZZZZ). Two knots = two patches (10 balls). Linked state = (|0_L 0_L> + |1_L 1_L>)/sqrt2.
H1 Bell from the sea: knot measurements built only from operators on each knot's own patch,
   A(t) = cos t Z_L + sin t X_L, settings a in {0, pi/2}, b in {pi/4, -pi/4}: CHSH |S| >= 2.8 (ideal 2.828).
H2 The link is stored between patches: entanglement entropy of patch A = 1 bit (+-0.01) - one ball short of the
   v75 area-law count would be irrelevant here; this checks the link costs exactly one bit of the sea.
H3 Stored non-locally: erasing ANY 2 of patch A's 5 balls leaves the logical information recoverable (the erased balls'
   state is identical for logical 0, 1 and +), for all 10 choices; erasing 3 balls does NOT (for some choice).
Expected: all PASS (standard results). This shows a 2D bit layer CAN hold linked knots' joint state, robustly and
non-locally; it does not show the soup's sea is such a code, or connect the code to the pilot-wave steering of v124-v126.
