# v345 z3dips — DIP1-T1: what stable structures does a three-dip (Z3) landscape support?

Pre-registered 13 Dec 2026 (00:40), before computing. Design: problems/DIP1_dip_landscape.md.

## Toy
Complex field phi on a 2D grid (256 x 256, spacing 0.5, periodic unless stated), energy density |grad phi|^2 + V,
V = (|phi|^2 - 1)^2 - eps Re(phi^3), eps = 0.3: three identical dips at angles 0, 2pi/3, 4pi/3 (Gyre's three-state ledger as a
landscape). Gradient-flow relaxation (the field slides downhill; anything stable survives).

## Runs
- R1 bubble: a disk (radius 40 cells) of dip 1 inside dip 0. Track the dip-1 area.
- R2 junction pair: a point where all three dips meet (winding +1) and its mirror (winding -1), 64 cells apart, periodic box.
  Track energy above the uniform vacuum.
- R3 pinned junction: disk with its rim held at three sectors (dips 0, 1, 2). Measure the angles between the three walls at the
  junction after relaxation.
- Wall tensions: straight walls 0|1 and 0|2, energy per length.

## Criteria
- D1 (closed particles): PASS for "particles as three-dip transitions" if any localized closed structure (R1 or R2) survives with
  finite size and energy after relaxation; FAIL if all collapse/annihilate.
- D2 (three families): count topologically distinct stable species up to symmetry and antiparticles (analytic, checked by equal wall
  tensions). PASS if 3, FAIL otherwise.
- D3 (Y-junction): three walls meet at a stable point at 120 +- 5 deg (R3). Reported as a structural match with the proton's Y-shaped
  flux tube, flagged in advance as generic (force balance of equal tensions).
No criterion will be changed after computing.
