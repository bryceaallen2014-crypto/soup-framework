# The fine-structure constant from flip rate and stiffness — pre-declared (2026-12-07)
Setup (v84): energy (U/2) sum E_b^2 + (K/2) sum_hex (curl A)^2 on the diamond bit sea, hbar = 1, lengths in units of a/4.
Speed of light (v84): c = 4 sqrt(U K). Coulomb law: two unit charges (one 'knot' each) feel V(r) = U kappa/(4 pi r) at large r,
with kappa from the lattice Green's function (computed here). So alpha = U kappa / (4 pi c) = (kappa/(16 pi)) sqrt(U/K).
Only the ratio U/K matters: alpha is one dimensionless number of the sea.
Hypothesis H (declared now, before computing kappa): 'one read per flip' - the stiffness of the strain and the flip rate are
equal, U = K (equipartition between holding a bit and flipping it).
Targets: the lattice describes the sea scale, where alpha is the electromagnetic coupling at the reduced Planck mass:
alpha^-1 ~ 106 (1-loop: 5/3 x 34.3 + 48.7); low-energy value 137.036 reported as well.
A1 PASS if H gives alpha^-1 within 5% of 106. A2 (reported) the U/K needed for 106 and for 137.036.
