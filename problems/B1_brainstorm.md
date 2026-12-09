# B1 brainstorm: an independent check of the balloon-skin boundary (paper, 2026-12-08 23:50)

Skin picture (v172, PRINCIPLES.md 3): strands in the boundary are stretched equally in both surface directions; knot
energy in the skin E = a E_1D(a); the skin tears at a = 3/2. Gave the matter amount 2.2x too little (7th variant: weak).

## Constraints
Any consequence must be checked against something other than the matter amount it was built for, or must be decisive.

## Candidates (with kill-test estimates)
1. **Release splash when a knot leaves the stretched skin for the bulk.** A knot in skin stretched 1.5 holds
   1.5 x 71.31 = 106.97 units vs 71.92 in the bulk: up to 48.7% of its rest energy can be shed as a splash.
   That splash thermalises (O2), adding entropy AFTER the matter bias is set (the bias is set during the crossing), so it
   dilutes v172's matter ratio: by up to 14-20x (2.47-4.1 knots per photon) -> 31-45x too little.
   The skin picture survives (S1, factor 10) only if at most 6-10% of the excess is radiated; the rest must stay in the
   skin or return to it. Decisive and cheap: one release simulation (like v166) with the skin scaling.
2. **Sign of the birefringence angle.** In-plane stretching is symmetric, so twist can only be released along the
   outward normal; earlier work found "release outward -> beta > 0". Measured beta is positive. Consistent, but not blind
   (sign already known). Low value.
3. **Bit density on the stretched skin.** Stretch 1.5 lowers the boundary bit density by 2.25; with the earlier one-ball
   information budget this moves mu from ~0.765 to ~0.34, at the edge of the allowed window [0.337, 1.042]. Speculative
   mapping (does the skin stretch apply to the budget?). Medium value.

## Ranking (payoff, odds, cost)
1: (3, 2, 3) -> first. 3: (2, 1, 2). 2: (1, 3, 3) but not blind.

## Proposed registered test (v175, variant 1 of 3 for B1)
Release a relaxed knot from biaxial skin stretch a = 1.5 (skin scaling, as v172) into unstretched bulk on the chain
(v166 method). Measure the fraction of the excess energy (35.05 units) radiated away from the knot after settling.
Prediction set from the constraint, not from a guess at the dynamics: PASS if the radiated fraction of rest energy is
<= 6% (skin picture survives at 4.1 knots/photon); FAIL if > 10%; between 6 and 10%: depends on knots per photon.
Pre-mortem: a FAIL kills the skin picture for the matter amount (the splash dilutes it 30-45x); a PASS adds an
independent dynamical check to the skin picture.
