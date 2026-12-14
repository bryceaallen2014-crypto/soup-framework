# SEA-T9 lens - RESULT (13 Dec 2026). Pre-registration sea/lens_predeclared.md (SHA-256 b6cc5f82..., commit 44b37e4).
# Code: sea/code/lens.py (2e4 Monte Carlo draws).
Procedure note (disclosed): the first run's bisection only bracketed the ends of each range and missed roots inside it (P has two
roots for the up-type family). Fixed to a grid scan finding every crossing, taking the weakest lens (smallest |strength|) as primary;
root counts reported. Criteria unchanged.

## Verdict: all three laws FAIL - no single lens strength balances both quark families
| law | set | strength up-type | strength down-type | 95% interval of difference | verdict |
|---|---|---|---|---|---|
| P power (m^p) | quoted | p = 0.195 | p = 0.070 | [0.121, 0.129] | FAIL |
| P power | 91 GeV | p = 0.226 | p = 0.083 | [0.139, 0.148] | FAIL |
| L+ raindrop linear | quoted | k = 2.0 | k = 15.8 | [-14.5, -12.6] | FAIL |
| L+ raindrop linear | 91 GeV | k = 3.2 | k = 29.0 | [-26.8, -23.9] | FAIL |
| L- inverse linear | both | no solution for either family | | | FAIL |
## What it says
- A lens that depends only on a quark's mass (window size) cannot do it: the two families need clearly different strengths
  (power law: p_up / p_down ~ 2.7). The distortion depends on the FAMILY, not just on how big each window is.
- The raindrop direction is right for the power law (heavier magnified more, p > 0), but its strength differs by family.
- The inverse lens (light quarks magnified most) cannot restore balance at all.
