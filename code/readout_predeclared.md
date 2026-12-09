# v144 pre-registration: knots read out positions from the gate layer (one model)
Layer: v143 gate rule (qwalk2.py), theta=0.15, wb=0.02, N=80, periodic. State: equal superposition of the ground state and the
lowest first-excited eigenvector (from levels()), so the layer is non-stationary.
Knots (readout rule, fixed): positions change only at the two shift sub-steps. At Sx a knot at site x hops +x with prob |psi_0(x)|^2/rho(x)
(psi just before the shift), else -x; at Sy' the same using the H-rotated components. (Bell-type rule; exact transport of rho.)
Ensemble 20000 knots, 1000 steps, seed 7. Coarse-grained TV distance on 8x8 blocks (100 cells) between knot histogram and rho.
R1 equivariance: knots sampled from rho at step 0 -> coarse TV <= 0.05 at every 50th step.
R2 relaxation: knots start uniform in square x,y in [+5,+15) (relative to centre) -> coarse TV at step 1000 <= 0.05,
   AND knot <r^2> at step 1000 within 5% of the layer's <r^2>(step 1000).
R3 relaxation is real: coarse TV at step 0 for R2 start >= 0.5.
PASS = R1, R2, R3. Recorded either way.
