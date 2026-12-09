# Does a breathing knot carry a relativistic internal clock (the root of de Broglie's matter wave)? — pre-declared (2026-12-08)
Chosen as a self-contained step (independent of the matter chain, which needs redesign after v121).
Medium: discrete sine-Gordon chain (v111), K/U = 20.46 (U = 1), so the medium's wave speed c = sqrt(K) = 4.52 grains per
time unit. Breather with rest frequency omega = 0.9 (exact continuum solution), boosted to speed v (Lorentz boost with this c),
placed on 1200 grains, evolved with velocity Verlet (dt = 0.02) for 300 time units, open ends with damping layers.
Measurements: centroid speed v_meas (energy-weighted position, linear fit); internal period T_lab from the zero crossings of
theta sampled at the moving centroid.
de Broglie's step: a moving clock in a medium whose waves travel at c must run slow by gamma = 1/sqrt(1 - v^2/c^2); that slow
clock, seen across space, is a wave of wavelength h/p.
D1 Rest breather: T_rest within 2% of 2 pi / 0.9.
D2 For v/c = 0.3 and 0.6: T_lab / T_rest within 3% of gamma(v_meas).
Expected: PASS (the continuum model is Lorentz-invariant; the test checks that the grainy medium keeps it). If it passes,
knots in this medium carry the relativistic clock that de Broglie's matter wave requires; it does NOT test quantum
interference or Bell correlations.
