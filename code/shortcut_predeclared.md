# v339 shortcut — diagnosis of v338's residual sharing: is it the direct links between the two caps?

Pre-registered 11 Dec 2026, before computing. Same graphs as v338 (twocap.py's generator, seed 338, same call order: identical
graphs). For each graph and f, compare:
 - I(f) as in v338;
 - I_cut(f): the same, after deleting only the direct links between cap A and cap B (Gamma[A, B] = 0);
 - X(f) = 2 x rank_GF(3)(Gamma[A, B]) (information carried by the direct A-B links, counted from both sides).
N = 800, 1600 (3 realisations), 3200 (2); f = 0.05-0.45 as in v338.

## Criteria
- D1 (the shortcuts are the direct links): at N = 3200, I_cut(0.15)/N <= 0.002 AND <= 20% of I(0.15)/N. PASS / FAIL.
- D2 (accounting): at N = 3200 and f = 0.10, 0.15, 0.20, X(f) is within 25% of I(f) - I_cut(f). PASS if all three.
- Reported, not scored: I_cut above the switch-on vs the flat-ball values (does flat agreement survive without the shortcuts?);
  number of direct A-B links per N.
This is a diagnosis, not a fix: deleting links changes the state and is not proposed as physics here.
No criterion will be changed after computing.
