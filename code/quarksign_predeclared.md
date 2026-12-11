# v273 pre-registration: do signed circulant roots (v269's phase windows) bring the quarks to Q = 2/3?
Filed 10 Dec 2026 before computing. Follows v226 (positive roots: (u,c,t) 0.849 / 0.888, (d,s,b) 0.731 / 0.748 in PDG-mixed / MSbar-at-M_Z
sets; FAIL) and v269 (in the circulant the signed eigenvalue is the native quantity; Q = sum m / (sum of signed roots)^2; leptons use the
all-positive window, neutrinos one negative).
Data: v226's two mass sets, unchanged (code/quarkkoide.py). No new literature.

## Criteria
- Q1: for (u,c,t) and (d,s,b), compute Q for each pattern with exactly one negative root (3 per family; overall sign irrelevant).
  PASS for a family if some one-negative pattern lands within 0.01 of 2/3 in BOTH mass sets (v226's tolerance and two-scheme rule).
- Q2 (look-elsewhere): 6 patterns x 2 families; report the chance a random log-uniform spectrum (v226's prior) gives a hit among the
  natural-family one-negative patterns in both schemes... simplified: chance per family that any of its 3 one-negative patterns is
  within 0.01 of 2/3 (single scheme), from the same random spectra as v226.
- Expectation: FAIL - flipping a small root shifts Q by little (the lightest root is tiny), and flipping a middle root overshoots.

## Recorded limits
Quark masses are scheme- and scale-dependent; Koide's lepton relation holds for pole masses, which light quarks do not have.
