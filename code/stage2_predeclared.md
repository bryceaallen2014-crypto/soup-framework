# Stage 2: the fold grows by itself (retarded gravity from the knot's own energy) — pre-declared (2026-12-07)
Replaces v119's assumed linear growth law with the geometry of light-speed propagation. Nothing else changes.
 - Knot sets at T_set = 3.93e17 GeV (s_set from v115); gravity strength fixed at the s_set value (medium constants fixed).
 - At time t after setting, grain i feels gravity only from grains j within light reach: |i - j| <= c t, with
   c = 0.5 grains per Planck time (grain = 2 l_P). Phi_i(t) = -gfac sum_{|i-j| <= c t} e_j / max(|i-j|, 0.5).
   The knot and its fold are solved self-consistently (quasi-static) at each sample time.
 - Rim exponent B(t) at t = 0, 4, 8, 12, 16, 24, 32, 48, 64, 96 t_P (slip barrier as in v113-v119), interpolated in t;
   barrier energy E_b(t) = B(t) T_set; after the last sample E_b stays at its final value.
 - Cooling, rate and eta exactly as v119: T(t) = T_set (t0/(t0 + t))^(1/2), Gamma = T exp(-E_b/T),
   eta = 3.42e-5 x (1 - exp(-integral Gamma dt)) x 2.466.
S1 PASS if eta within x3 of 6.1e-10 (2.0e-10 to 1.8e-9).
S2 Report the time at which B(t) has fallen halfway from 17.8 toward its final value (effective growth time).
No prediction of the outcome is made (v119's sensitivity showed it spans 0.035x to 5.2x).
