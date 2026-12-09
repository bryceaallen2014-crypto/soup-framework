# Amendment 2 to the PR1 test (2026-12-09 00:50), before any code is written or run
Building the code exposed details the first amendment left open. Fixed now, chosen without reference to 4.51:
- Tube: n = (sin T cos(phi + k z), sin T sin(phi + k z), cos T), azimuthal winding 1 (phi = angle around the axis), axial
  twist k with k R = 1 (pitch 2 pi R, the standard force-free choice), T(r) = pi (1 - r/R) for r < R, 0 outside;
  R = d/2 for thickness d = 3, 4, 5 grains.
- Grid 32 x 32 x 128, periodic (z twist commensurate: k rounded so 128 grains hold a whole number of turns).
- Dynamics: n_tt = force projected on the sphere, unit length restored each step, dt = 0.02, uniform damping 0.05,
  run time 200 (crossing-time units); skin site coefficient U a^2 (a = 1.5) ramped to U over 2.51 time units.
- Measurement: excess energy per z-slice at the end; bead spacing = 128 / (dominant Fourier mode number, mode >= 2).
  If the tube's excess energy falls below 5% of its start (collapsed or unwound), that thickness counts as "no beading".
- Q1 as registered: extrapolated spacing/thickness at d = 1 (straight line in 1/d through the three points) = 4.51 +/- 5%.
  If any thickness shows no beading, Q1 FAILS.
