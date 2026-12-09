# v183 pre-registration: derive the 2/3 weight (R4 fix 1), paper only
Date: 2026-12-09. Paper derivation, no code.

Claim to test: knot size L satisfies L^3 = a^2 R, i.e. ln L = (2/3) ln a + (1/3) ln R,
from 2D-to-3D counting alone (a = grain, R = eternal horizon).

Proposed derivation (written before working it through):
- The horizon layer holds N_2D = (R/a)^2 independent bits (principle 2 plus 1 nat per grain).
- Counting rule (NEW, flagged): the bulk can hold only as many independently
  distinguishable cells as the screen has bits. A cell of size L gives
  N_3D = (R/L)^3 cells. Set N_3D = N_2D, which gives L^3 = a^2 R.
- Knots are the smallest stable distinguishable cells, so they sit at L.

Tests:
T1 Uses only adopted principles plus the one counting rule (no fitted number).
T2 Moratorium: the counting rule must come with a written prediction that could fail.
T3 Number: L/a in 10^18.8 to 10^22.1. Already known to pass (1.7e20), so this is NOT evidence.
T4 Literature: if the rule is already published, record it as a connection and check its observational status.

Pass: T1 and T2 hold. Fail: needs a second new rule or fitted number, or no failable prediction exists.
Variant budget: 1 of 3 (fix 1).
