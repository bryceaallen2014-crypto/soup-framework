# v267 pre-registration: is branch H (three-state honeycomb ledger) compatible with Gyre's CosMIn route to Lambda?
Filed 10 Dec 2026 before computing. Context found while looking for a new angle on Lambda:
- Dec 6 (code/gravity/cosmin.py, left.py, bits): CosMIn (Padmanabhan & Padmanabhan) rho_Lambda = (4/27) rho_inf^(3/2) rho_eq^(-1/2) exp(-9 pi I_c)
  with I_c = 4 pi mu; rule W1: mu = r^2 / l_P^2, r = sqrt(cell x phi / pi), cell = Planck areas per unit of information, phi = packing
  fraction. mu = 1 needs V^1/4 = 1.14e15 GeV; allowed window mu in [0.337, 1.042] (BBN floor 10 MeV; B-mode limit V^1/4 < 1.4e16 GeV).
  X1: random packing allows only bits (k = 2); trits give mu 1.17-1.22 - excluded.
- Dec 9 (C22, v209): the ledger was later DECIDED to be a three-state honeycomb (branch H): one trit per 4 ln 3 Planck areas.
  Nobody re-ran W1 for branch H. Literature (re-read now): Padmanabhan 2016 (arXiv 1611.03505), general form and the meaning of 4 pi.

## Criteria (rule W1 unchanged; only the cell and packing of branch H inserted)
- H1 (main): branch H = hexagonal packing (phi = pi / (2 sqrt 3)), cell = 4 ln 3 -> mu_H. PASS if mu_H is inside [0.337, 1.042].
  Expectation: mu_H = 1.27 -> V^1/4 ~1e22 GeV, far above the B-mode limit (and the Planck scale): FAIL.
- H2 (robustness): the same with square (mu = ln 3 = 1.099) and random (1.21) packing of trits - expected FAIL as well; the trit cell
  alone puts mu above 1.042 for any packing fraction > 0.745.
- H3 (margin): how far data would have to move for H to fit: the factor in V^1/4 between H's requirement and the B-mode limit.
- H4 (consequence, recorded for the user, not a verdict): CosMIn with Gyre's own ledger rule and branch H are incompatible. Options:
  keep H and drop CosMIn as Lambda's mechanism (Lambda stays an input); keep CosMIn and revisit the LH1 fork (bits / branch L);
  or change W1 (new rule = new variant, must be justified first).

## Recorded limits
W1 is a heuristic (budget = one ledger cell's surface); instant reheating and the Dec 6 values of rho_eq, rho_Lambda; the tensor bound
r < 0.036 (V^1/4 < 1.4e16 GeV).
