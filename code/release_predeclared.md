# v166 pre-registration: release of a stretched strand into the diamond spacing (user: immediate, like a droplet letting go)
Model: v113/v158 chain (K/U = 20.46, 200 grains, ends at 0 and 4 pi = 720-deg twist). Strand state = static relaxed knot at
code-layer stretch a = sqrt(3/2) (links K/a, sites U a). Release: parameters switched to a = 1 at t = 0, theta_dot = 0.
Dynamics: theta_tt = -dE/dtheta (unit inertia), velocity Verlet dt = 0.02, damping 0.5 on the outer 30 grains each side (sponge).
Predicted release energy (static, computed before dynamics): dE = E_{a=1}(stretched state) - E_{a=1}(relaxed a=1 knot).
Wave speed c = sqrt(K/U) = 4.52 grains/time; knot width W = number of links with twist > 0.05 in the relaxed a=1 knot.
R1 (energy): energy lost to the sponge by t = 300 equals dE within 15%.
R2 (immediate, the droplet): the core width first comes within 10% of W by t_form <= 2 W / c.
R3 (no unwinding): max link twist difference stays below pi at all times (no phase slip).
PASS = R1, R2, R3.
