# SEA-T10 result: induced gravity from passing dips - FAIL (15 Dec 2026)

Pre-registration: sea/inducedG_predeclared.md (commit 89a0105, hash in code/soup_predictions_SHA256.txt). Code: sea/code/inducedG.py.

| Case | N_eff | N_eff / N_req (N_req = 165.6) | predicted G / measured G |
|---|---|---|---|
| Primary: SM + 3 nu_R, minimal Higgs | 4 | 0.024 | 41 |
| Secondary: no nu_R | 1 | 0.006 | 166 |
| Secondary: conformal Higgs | 0 | 0 | no induced gravity |

Verdict: FAIL (outside the factor-3 window by ~14x). Non-blind, as disclosed.

## Pause and analyse
Diagnosis: the Standard Model's bosons and fermions nearly cancel in the induced term (+4 scalars, +48 Weyl fermions, -48 from 12
vectors). The passing dips of the known fields, cut off at the grain, give gravity about 40x too strong (G too large, Planck mass
too small by ~6.4x). Gravity would need ~162 more net "+1" fields, or a cutoff ~6.4x higher than the grain.
Possible fixes (none adopted): (1) many more fields than the Standard Model (a hidden sector); (2) a cutoff above the grain - but
l_grain is already recorded and moving it to fit would be tuning; (3) the condensate's own grains, not the particle fields,
supply most of the stiffness (gravity as the condensate's elasticity, Volovik-style) - S21's "dips pull below threshold" can stand
while "passing dips of the known fields ARE gravity" does not; (4) the one-loop Sakharov estimate is scheme-dependent beyond the
factor allowed.
Decision (pending user): keep S21's first part (dips pull on each other below threshold; passing dips' net pull averages out; held
dips keep it). Drop or demote the "collectively the passing dips are gravity" clause to an open idea.
