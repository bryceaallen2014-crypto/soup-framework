# Packing of the 2D sea's bits - pre-declared test (2026-12-06)
Bits = identical touching circles. Three packings: square lattice, hexagonal lattice, random jammed (fast-compressed soft disks, periodic box).
"Distance" in the sea = number of circle-to-circle hops along touching contacts (graph distance), the only ruler the bits themselves supply.
P1 Isotropy of distance: for pairs 30-45 diameters apart, mean (hops x diameter / straight-line distance) in 18 angle bins (0-180 deg).
   Anisotropy A = max/min - 1. PASS if A < 2%. Expected: square ~41% (fail), hex ~15% (fail), random < 2% (pass).
P2 Isotropy of information content: circles counted inside rotated square patches (side 40 diameters, 12 angles, 400 placements each).
   PASS if mean count varies < 1% with angle. (Expected all pass: content is isotropic even when distance is not.)
P3 The "4": radius per circle needed for area/(4 l_P^2) nats, r = sqrt(4 phi/pi) l_P, phi = packing fraction.
   PASS (for random) if r within 5% of 1.000 l_P. Square gives exactly 1.000 by geometry (not counted as a test).
Survivor rule: a packing survives only if it passes P1 and P2.
