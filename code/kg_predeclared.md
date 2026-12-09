# v138 pre-registration: sea-derived (Klein-Gordon) wake; de Broglie smoothing automatic
Model kgwake.py (discrete ticks, KG Green's function read at own ticks, paraxial: h = cos(pi d^2/(c^2 s))/s * exp(-s/Me)),
c^2 = 0.14, clock 2pi/tick, Me=10, gam=0.2. Lag bug fixed before registration (disclosed). Coupling sign/size from
unscored calibration: knot cannot self-start; stable straight speeds ~0.21 (C=0.0045), ~0.30 (C=0.008).
Theory (kg_theory.py, computed before sims; kgth_0.0045.npy, kgth_0.008.npy): rung edges in speed*radius coincide across
speeds; rung period ~0.19 in u*R = ~8.5 hbar/m (hbar/m = c^2/2pi = 0.0223). Recorded as theory result: NOT Bohr's step.
Sims: C in {0.0045, 0.008}; 50 kappa log-spaced in [0.004,0.15]; seed 5; start x=0, v=(0.14,0); N=3000;
R = mean|x|, u = mean step length, last 1000 ticks. Hit = within 0.05 of a stable predicted radius at that kappa (bands of >=3 points).
K1: hit(own-C theory) >= 0.60 at both C.
K2: hit(own-C theory) >= 1.5 x hit(other-C theory), at both C.
K3: rung with u*R in [0.08,0.20] at both speeds (C=0.0045 band u*R 0.085-0.197; C=0.008 band 0.080-0.190): needs >=2 hits each;
    mean(u*R) ratio (0.008/0.0045) in [0.92,1.08] AND mean R ratio <= 0.85.
PASS = K1,K2,K3. Recorded either way.
