# Strong-field shadow + knot stiffness - pre-declared (2026-12-06)
G1 Black-hole shadow of the soup's one-geometry metric ds^2 = -e^{-2m/r}dt^2 + e^{2m/r}(dr^2 + r^2 dOmega^2) (isotropic, exponential).
   Shadow impact parameter b = min_r r e^{2m/r} = 2e m (photon sphere at r = 2m). delta = b/(3 sqrt3 m) - 1.
   EHT Sgr A*: delta = -0.08 +- 0.09 (VLTI), -0.04 +0.09/-0.10 (Keck). PASS if within 2 sigma of both.
   (No rotation included; Kerr spin lowers delta by up to 0.08 in GR.)
W1 Full vs half, settled by direct measurement. Short waves u e^{ik.x} (u perpendicular to n) on the relaxed knot (knot_f64_field.npy):
   local stiffness S(x) = 1 + |a|^2 (1 - (khat.ahat)^2), a_i = n.(d_i n x u); averaged over wave direction and polarisation:
   S(x) = 1 + |dn|^2 / 3 (code units, same normalisation as E2 and E4).
   Coupling felt by the wave is weaker by <S>, energy-density weighted over the knot (primary).
   Volume average inside the knot radius (1.40) reported as secondary.
   PASS if primary <S> >= 1.61 (needed, fullturn.json).
