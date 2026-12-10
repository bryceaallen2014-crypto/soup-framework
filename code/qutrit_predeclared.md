# v229 pre-registration: does branch H's three-state ledger do the entanglement bookkeeping? (qutrit rerun of v127-v130, numerics)
Date 2026-12-09 22:15. Claude, user-chosen. v127-v130 passed with QUBIT codes; branch H's grains are three-state, so the storage half of the
entanglement bridge must work with QUTRITS. The steering half (pilot-wave guidance by the layer) is not rerun: dropped by F3/v223.
Codes: three-qutrit code [[3,1,2]]_3 (Cleve-Gottesman-Lo; the Almheiri-Dong-Harlow toy of holographic error correction):
 |0> = (|000>+|111>+|222>)/sqrt3, |1> = (|012>+|120>+|201>)/sqrt3, |2> = (|021>+|102>+|210>)/sqrt3.
Perfect tensor AME(4,3): (1/3) sum_{i,j} |i, j, i+j, i+2j> (mod 3).
U1 Storage + Bell: two logical qutrits, one per 3-qutrit patch, maximally entangled. CGLMP value from patch-local measurements (logical
   projectors V P V^dagger acting on one patch only) must equal the unencoded value 2.8729 (local bound 2) to 1e-6. Erasure: every single
   physical qutrit carries zero information about the logical state (I(R:q) = 0 to 1e-9) and every pair carries all of it (2 ln 3).
U2 Link cost: entropy of one patch in the linked pair = ln 3 exactly (1e-9) - one honeycomb cell's worth (C22).
U3 Minimal-cut rule: a chain of three AME(4,3) tensors (8 boundary qutrits on a circle, 56 contiguous arcs): S = (min cut) x ln 3 for
   every arc (0 violations, tolerance 1e-9); AME property of the tensor verified first.
U4 No-signalling: 20 random unitaries on Alice's patch leave Bob's patch state unchanged to 1e-12.
FAIL of any => branch H's three-state ledger cannot play the entanglement-storage role the qubit toy did.
