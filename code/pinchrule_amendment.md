# Amendment to pinchrule_predeclared.md (hash 16335c3b...), fixed before any code is written (2026-12-09 00:55)
User decision (PRINCIPLES.md 7): strands are liquid-like throats (conserved content, surface tension), not horizons.
Model choices now fixed (from problems/PR1_design.md):
1. Field: unit 3-vector n on a cubic grid, vacuum n = z, link coupling K and easy-axis coupling U from the soup chain
   (K/U = 20.46, lattice units); no new parameters.
2. Conserved quantity: the twist (linking) carried along the strand; strand initialised as a straight twisted tube.
3. Collapse stop: no new term. Strands of thickness 3, 4 and 5 grains are simulated; the spacing/thickness ratio is
   extrapolated to one grain by a straight-line fit in 1/thickness. Q1 is scored on the extrapolated ratio:
   4.51 +/- 5% PASS; otherwise FAIL. If no strand beads at any thickness, Q1 FAILS.
4. Release: stretched as the skin (a = 1.5), relaxed at the expansion-paced rate (2.51 knot crossing times), small random
   noise (amplitude 1e-3, fixed seed), periodic along the strand, length >= 20 thicknesses.
5. Validation before the registered runs (allowed to be inspected): energy conservation without damping; an untwisted
   tube shrinks (expected: no conserved content). Neither involves the spacing.
Variant budget: 3.
