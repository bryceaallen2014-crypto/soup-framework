# v154 pre-registration: does a condensing sea expel untranslated twist and lock knots in at condensation? (Meissner + Kibble-Zurek)
Model tdgl.py (2D TDGL superconductor with gauge field; engineering checks: stable; field stays exactly uniform without
condensation). N=96 (48 xi), dx=0.5, dt=0.01, kappa=2 (type II), noise 1e-4, cooling T: 1.5 -> 0.1 Tc linearly over 1.4 tauQ.
"Untranslated twist" = applied flux B0=0.02 (~7.3 flux quanta; below Hc1 ~0.15). Interior = cells >= 16 from the edge (8 xi ~ 4 lambda).
Runs: B0=0: tauQ 200, 1600 x seeds 0,1 ; B0=0.02: tauQ 200 (seed 0), 1600 (seeds 0,1).
Measured at T = 1.2, 0.5, 0.1 Tc: vortex count nv (interior plaquettes with |winding|>=1), net winding, interior B, mean |psi|.
M1 (nothing sets before condensation): interior mean |psi| < 0.1 at T = 1.2 Tc in every run.
M2 (expulsion): B0 runs with tauQ 1600: interior B/B0 < 0.2 at the end (both seeds).
M3 (knots lock in at condensation, Kibble-Zurek): B0=0, nv at T=0.5 Tc averaged over seeds: fast/slow >= 1.5.
M4 (what stays is quantized): every B0 run at the end: |net winding - interior flux/2pi| <= max(1, 0.2*|interior flux/2pi|).
PASS = M1-M4. Recorded either way. Known physics (Meissner; Kibble-Zurek in superconductors); this checks the soup picture's mechanism.
