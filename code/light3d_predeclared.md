# v231 pre-registration: R1 - light with two polarizations and one speed from a 3D medium whose only stiffness is twist (numerics)
Date 2026-12-09 22:45. Claude, user-chosen. Prior art (expected to pass): MacCullagh's rotationally elastic medium (1839) - energy depends only
on the local rotation (curl) of the displacement, so only transverse waves propagate - reproduces the source-free Maxwell wave equations
(u_dot ~ E, curl u ~ B). Soup reading: "light is the twist of the medium" (C12) in its simplest mechanical form.
Model: displacement u on a periodic cubic grid (numerical device; spacing a), energy = (rho/2)|u_dot|^2 + (K/2)|curl_a u|^2 with a forward-
difference curl and NO compression stiffness; c = sqrt(K/rho). Dispersion from the discrete operator; time-domain leapfrog via FFT, 64^3.
E1 Two transverse modes: for k a <= 0.1 along 13 directions (3 axes, 6 face diagonals, 4 body diagonals) omega/k = c to 1% and polarisation
   perpendicular to the discrete wave vector (|p . D_hat| < 1e-9).
E2 No propagating longitudinal mode: omega_L = 0 (< 1e-10 c/a) in every direction.
E3 Time domain: a transverse pulse along x and along (1,1,1) moves at c to 2%; a longitudinal (compression) pulse does not move (centroid
   shift < 2% of the distance a transverse pulse covers in the same time).
E4 Grain-scale dispersion (soup-specific, failable): expand omega^2 = c^2 k^2 [1 - g(direction) (k a)^2 / 12 + ...]; with a = 2.096 l_P
   (branch H grain spacing, C22) the speed of a photon of energy E differs from c by ~ (E / E_QG2)^2. PASS if E_QG2 > 6e-8 E_Planck for
   the worst direction (LHAASO GRB 221009A, quadratic, 95%). Note: the soup's grains are random events, not cubic; a random structure
   averages the direction factor but keeps the same order, so the cubic value is the conservative case.
FAIL of E1-E3 = a twist-only medium does not carry Maxwell light; FAIL of E4 = grain-scale structure would already be visible.
