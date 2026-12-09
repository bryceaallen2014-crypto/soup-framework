# v155 pre-registration: do knots lock in AT condensation? (Kibble-Zurek, counted at half-condensation)
Model tdgl.py (v154), B0=0, kappa=2, N=96, noise 1e-4, cooling T: 1.2 -> 0.6 Tc over 0.6 tauQ.
Count time (fixed by physics, not by T): first moment interior mean |psi| >= 0.5*sqrt(1 - T/Tc) (half-condensed).
nv = interior plaquettes with |winding| >= 1 at that moment. tauQ in {100, 400, 1600}, seeds 0, 1 (mean per tauQ).
K1: nv(100) > nv(400) > nv(1600) (slower cooling traps fewer knots).
K2: fitted exponent p in nv ~ tauQ^-p lies in [0.25, 0.75] (mean-field KZ in 2D: 0.5).
K3: half-condensation happens after T crosses Tc (T_count < 1.0) in every run (nothing locks in before condensation).
PASS = K1-K3. Corrects v154's M3 protocol (counted too late).
