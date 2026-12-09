# Colour from the hexagonal sea's three-group pattern - pre-declared (2026-12-07)
Model: triangular lattice (the hex sea's ball centres), each site q in {0,1,2}; energy = number of neighbour bonds with different q
 (ferromagnetic 3-state Potts; equivalent to the three-sublattice A/B/C order by relabelling q -> q - sublattice mod 3).
Zero-temperature limit reached by slow Metropolis annealing, sublattice-parallel updates.
Q1 Seams as strings: strip of height H with left edge fixed to q=0 and right edge to q=1. Seam energy vs H for H = 20,40,60,80.
   PASS if a straight-line fit E = sigma H + c has R^2 > 0.99 (cost per length fixed).
Q2 Y-junction: disk of radius 45 whose rim is fixed in three arcs of q = 0,1,2 spanning 100, 120, 140 degrees (deliberately uneven).
   PASS if the three seams meet at a single interior junction with all three angles within 120 +- 12 degrees.
Charge thirds (interpretive, not scored): crossing a seam shifts the A/B/C label by one third of a cycle (2 pi / 3).
