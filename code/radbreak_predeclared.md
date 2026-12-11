# v280 pre-registration: do quantum corrections break the reflection enough for leptogenesis? (one-loop RG + numerics)
Filed 10 Dec 2026 before computing. Follows v278 (M_R = M P, Dirac Yukawa Y = y H / lambda_max), v279 (exact reflection conserves CP;
eta_B = 6.1e-10 needs reflection breaking >= ~0.6%). No new literature. One-loop running of the heavy Majorana mass between the grain scale
Lambda = 1.2e19 GeV and M (recalled; overall factor uncertain by ~2): 16 pi^2 dM_R/dt = 2 [A^T M_R + M_R A], A = Y^dag Y, t = ln mu.
Leading log: M_R(M) = M P - (2 ln(Lambda/M) / 16 pi^2) (A^T M P + M P A) (running down). Seesaw scale M = y^2 x 6.1e14 GeV (v278 J4).
Algebra noted beforehand: P A P = A^T, so A^T P + P A = 2 P A - complex symmetric because A carries the circulant phase delta.

## Criteria
- R1 (automatic breaking): the reflection-breaking part of the correction (the part not commuting with P / not real) is nonzero, of size
  ~ y^2 ln(Lambda/M) / 8 pi^2. PASS if >= 0.6% for some y <= 1. Expectation: PASS (~12% at y = 1).
- R2 (CP): CP invariants Im[(h_ij)^2] / (h_ii h_jj) in the heavy-mass basis (Takagi) are nonzero. PASS if > 1e-6. Expectation: PASS.
- R3 (the excess): scan y in [0.05, 1] (M = y^2 x 6.1e14 GeV); compute eta_B with v279's resonant formula and washout. PASS if
  6.1e-10 is reached for some y in [0.1, 1] (a natural Yukawa). Report the y (and M) that give it. Expectation: PASS, y ~ 0.2-1.
- R4 (cost, reported): how far the corrected light masses move from v278's lambda^2 (Koide Q of the light Majorana masses).
- Honest scope: y is a free number; if R1-R3 pass, the breaking's ORIGIN is explained (quantum corrections), but eta_B is reproduced by
  choosing y, not predicted.

## Recorded limits
Leading-log one loop; overall factor ~2 uncertain; washout order-of-magnitude; flavour effects ignored; Takagi with lifted degeneracy.
