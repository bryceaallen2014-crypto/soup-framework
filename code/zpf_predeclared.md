# v142 pre-registration: sea zero-point jiggle vs the classical collapse (SED-type test)
Model: field.py dynamics (v141) + zpf.py: lattice KG sea filled with zero-point field, mean energy hbar*w_k/2 per mode, hbar = m c^2/w0 = 1
(clock q0=1 already carries hbar*w0/2). Periodic box, NO sponge. Grid N=128, dx=0.5, dt=0.1 (engineering check, unscored:
mode energy exact at start; apparent +25% at dt=0.2 is a steady half-step measurement offset, 5% at dt=0.1).
Knot M=1, bowl wb=0.05, circular start. T=6000. <R^2> = time average over t in [3000,6000].
Runs: g in {0.3, 0.6} x R0 in {2, 5, 8} x field seeds {1,2} = 12; control: no zero-point field, g=0.3, R0=5 (1 run).
Quantum ground-state target: <R^2> = hbar/(m wb) = 20.
Z0 (control): no-jiggle run <R^2> < 5 (collapse continues).
Z1: grand mean <R^2> over the 12 runs in [15, 25].
Z2: mean(g=0.6)/mean(g=0.3) in [0.75, 1.33] (coupling-independent balance).
Z3: max/min of start-means (pooled over g, seeds) <= 1.33 (start-independent).
PASS = Z0..Z3. Recorded either way.
