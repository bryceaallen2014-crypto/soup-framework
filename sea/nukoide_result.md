# SEA-T7 nukoide - RESULT (13 Dec 2026). Pre-registration sea/nukoide_predeclared.md (SHA-256 ae17bd4c..., commit 6965732).
# Code: sea/code/nukoide.py. Inputs: NuFIT 6.0 (both variants); DESI DR2 + CMB (LambdaCDM) sum < 0.064 eV (95%).

## Verdict: PASS
The S11 rule (balanced three-corner knot, Q = 2/3) fits both measured splittings with exactly ONE solution per ordering, each with
one negative root (allowed by the rule):
| ordering | m1 / m2 / m3 (meV) | sum (eV) | m_beta (meV) | vs cosmology |
|---|---|---|---|---|
| normal (favoured) | 0.36 / 8.66 / 50.3 | 0.0594 (0.0592 w/o SK-atm) | 8.9 | below 0.064 - ALLOWED |
| inverted | 49.4 / 50.2 / 2.93 | 0.1026 | 49 | above 0.064 - EXCLUDED |
So the rule PREDICTS normal ordering and a sum of 0.0592-0.0594 eV with an almost massless lightest neutrino (0.36 meV).
## Honest status
- Matches the outcome Gyre found earlier (disclosed; pinned) - same structure, reached independently from S11 here.
- Sum is only ~0.6 meV above the normal-ordering floor (~0.0587 eV): next-generation cosmology (sigma ~ 0.01-0.02 eV) cannot tell it
  from "lightest neutrino exactly massless". m_beta 8.9 meV is far below KATRIN-type reach. Testable content today: normal
  ordering + sum at the floor - generic for any nearly-massless-lightest model.
- Risk shared by ALL normal-ordering models: if cosmology settles below ~0.0587 eV in LambdaCDM, this fails with them.
