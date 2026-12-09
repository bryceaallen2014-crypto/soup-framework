# Glueballs as knotted flux loops in the three-colour-frame medium - pre-declared BEFORE looking up lattice values (2026-12-07)
Medium: 3D SU(3) flag medium, E = ∫ [ 1/2 sum_a tr(d_i P_a)^2 + sum_a sum_{i<j} (F^a_ij)^2 ], F^a_ij = -i tr(P_a [d_i P_a, d_j P_a])
 (forward differences for the first term, central for the second - the grid-escape fix). Seeds: Hopf charge 1 and 2 knots (rational maps
 W = psi1^m / psi0^n, (m,n) = (1,1), (2,1)) embedded via SU(2) in SU(3); relaxed by L-BFGS with all colour directions free.
Mapping (fixed now): lightest glueball (0++) = charge-1 knot; next distinct glueball (2++) = charge-2 knot. Mass ratio = E_2/E_1.
G1 PASS if E_2/E_1 is within 10% of the lattice m(2++)/m(0++) (pure-gauge SU(3)).
Checks: report the embedded (sphere-only) ratio as well, and how far the relaxed knots leave the sphere slice (max |P_3 - e3 e3^T|).
