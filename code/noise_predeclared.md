# v135 pre-registration: background jiggle removes start-dependence; time shared across theory rungs
Model wake5.py = wake3 + velocity jiggle sigma*sqrt(dt)*N(0,1) per substep. C=0.005.
Test points (theory rungs from orbit_theory, v134):
 P1 Me=15 kappa=0.009 rungs {0.50,0.96,1.41,1.82}; P2 Me=15 kappa=0.012 rungs {0.48,0.94,1.38}; P3 Me=10 kappa=0.015 rungs {0.99,1.32}.
Starts: A = rest at centre; B = on outermost rung, x0=(R_out,0), v0=(0,u_theory(R_out)).
Noise levels sigma in {0, 0.003, 0.01, 0.03}. Seeds 0,1,2 per (point, sigma, start). N=15000 ticks, burn-in 2000.
Occupancy: each sample r=|x| assigned to nearest rung if within 0.07, else 'gap'. Pool seeds per start.
TV = total variation distance between start-A and start-B occupancy vectors (rung bins + gap bin).
E1: some sigma>0 gives TV < 0.20 at all three points.
E2: at sigma=0, TV > 0.40 at >=2 of 3 points (history decides without jiggle).
E3: at the smallest sigma satisfying E1, rung (non-gap) time fraction >= 0.60 at all three points (pooled A+B).
PASS = E1 and E2 and E3. Recorded either way.
