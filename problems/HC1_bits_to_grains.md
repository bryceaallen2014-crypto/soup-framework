# HC1: are the grains the inside view of a three-state code on the horizon? (design note, 11 Dec 2026, after v335)

User (11 Dec, 23:06): grains are not intuitive. What is: one spherical horizon holding a finite number of bits that must be
"paid back", splayed out across 3D space. If it runs on bits, what does that look like in 3D? Can it replace the grains?

## The picture
Holography: the information inside a region is capped by its surface area; interior points are encoded across large boundary
patches; distance = how correlated the boundary bits are. Gyre's ledger is three-state, and three-state units (qutrits) are the
natural size of holographic error-correcting codes (the three-qutrit code of Almheiri-Dong-Harlow 2015) - a coincidence in Gyre's
favour. Known gap between the two camps: causal sets (grains) count entanglement by volume unless cut off by hand; a code caps
it at area. Bridge idea: grains = the inside view of a three-state code, randomness included.

## What could go wrong (stated before testing)
- A fully scrambled set of horizon bits is known to behave like a black hole (Page): no interior space, just a thermal blob.
  If so, "bits alone" do not make space; the interior needs a structured, low-scramble state - wiring that someone chooses.
- A code wired on a regular lattice gives direction-dependent "area" (a cubic lattice counts a diagonal cut sqrt3 times more
  than an axis cut). Isotropic space then needs the wiring itself to be random - grains again, in a new role.

## Test v336 (code/bits_predeclared.md)
B1 scrambled sphere: do random qutrits on a sphere encode a flat interior or a black hole?
B2 isotropy: does random (Poisson) wiring give direction-independent area where a lattice does not?
B3 area law: does a code wired through random grains cap bulk regions by area (r^2) not volume (r^3)?
