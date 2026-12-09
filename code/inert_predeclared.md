# v139 pre-registration: frictionless inertial knot + sea-derived causal wake
Model inert.py: bowl x''=-w^2 x (frictionless, velocity Verlet, 10 substeps/tick); wake impulse each tick
v -= C * sum dh/dd * (x-x_j)/d, full causal 2D KG Green's function cos(2pi tau)/tau, tau=sqrt(s^2-d^2/c^2), c^2=0.14,
tau floored at 0.5 tick (stated regularization), zero outside light cone, Me=10.
Theory (computed before sims): tangential wake force has a steady trend, no ladder.
 Radiating sign (C<0 here): single stable ground orbit R_g = 0.439 (w=0.08), 0.317 (w=0.12); no excited rungs.
 Bohr ground sqrt(hbar/mw) = 0.528, 0.431 (hbar/m = c^2/2pi) -> R_g^2/(hbar/mw) = 0.69, 0.54 (NOT Bohr scaling).
 Opposite sign (C>0): runaway outward for R >~ 0.4.
Sims: w in {0.08,0.12}; starts R0 in {0.3,0.6,0.9,1.2,1.5,1.8,2.1,2.4} on circular orbit (v = w R0 tangential); N=8000 ticks;
R_final = mean |x| over last 500 ticks.
I1: C=-3e-4: R_final within 0.05 of R_g for >=7 of 8 starts, at both w.
I2: C=+3e-4: for starts R0 >= 0.9, R_final > 1.3*R0 for all, at both w.
PASS = I1 and I2. Recorded either way.
