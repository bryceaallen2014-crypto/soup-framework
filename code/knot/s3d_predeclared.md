# v179 pre-registration: the soup's own light holds a 3D knot open (S3D check), 2026-12-09 12:50

Problem S3D (problems/S3D_brainstorm.md). Variant 1 of 3.

## Rule being registered (fixed now, from existing soup numbers)
Lattice units (grain = 1). Energy E = c2 sum_links |d n|^2 + c4 sum |d_i n x d_j n|^2 + U sum (1 - n_z), with
c2 = K/2 (chain stiffness K = 20.46, U = 1; the chain's link energy K(1 - cos) ~ (K/2) dtheta^2) and the light
coefficient c4 fixed by requiring the knot's energy-weighted rms radius to equal the chain knot width sqrt(K/U) = 4.52
grains in the pure light + stiffness model: c4/c2 = (4.52/1.40)^2 = 10.42 (1.40 = rms radius at c4 = c2, knot.py 4 Dec).
Definitional choice disclosed: rms radius vs chain width could differ by a factor up to ~2.

## Run
Grid 41^3 (half-width 20 grains), edges fixed to vacuum n = z, forward differences for the stiffness term and central
for the light term (as knot.py), L-BFGS relaxation from a Q = 1 Hopf texture of radius ~5.2. Two runs:
- V (validation, allowed to inspect first): U = 0 (pure light + stiffness), checks the lattice reproduces the rule's radius.
- R (registered): U = 1 (the soup's gap included).

## Predictions for run R
- Q1: stays tied: Hopf charge within 0.1 of 1 at the end.
- Q2: rms radius between 3.6 and 5.4 grains (4.52 +/- 20%; the gap term is expected to shrink it somewhat).
- Q3 (code check, Derrick balance with the gap): |E2 - E4 + 3 E0| < 3% of E.
- Verdict: PASS if Q1, Q2 and Q3 hold.
