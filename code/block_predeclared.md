# v145 pre-registration: block-level readout (fixes v144b parity lock)
Layer and state exactly as v144b (theta=0.15, wb=0.02, N=80; equal superposition of ground and first-excited eigenvector sel[2]).
Knot position = 2x2 block (40x40 blocks). At each shift sub-step (Sx, then Sy' in the H-rotated basis), compute block-level
probability flows of the layer (each site component goes +-1; summed into destination block: back, stay, forward); a knot in block B
moves to B-1 / stays / B+1 with probability flow/P(B). Exact block-level transport (Bell-type, block beables).
20000 knots, 1000 steps, seed 7. TV on 4x4-block cells (= the same 8x8-site cells, 100 cells). <r^2> from block centres for both
knots and layer (layer rho summed per block).
R1: equilibrium start (sampled from block rho) -> TV <= 0.05 at every 50th step.
R2: wrong start (uniform over blocks covering sites [c+5,c+15)^2, i.e. blocks [c/2+3, c/2+7]^2 region) -> TV(1000) <= 0.05 and <r^2> within 5%.
R3: wrong-start TV(0) >= 0.5.
PASS = R1,R2,R3. Unscored: same to 4000 steps.
