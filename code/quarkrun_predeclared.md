# v274 pre-registration: does running quark masses up to the grain scale bring Q to 2/3? (one-loop RG, numerics)
Filed 10 Dec 2026 before computing. Follows v226 / v273 (quarks miss Q = 2/3 at low scales, any signs). User asked for the
strong-force-correction long shot under strict pre-registration.
No new literature. Standard one-loop SM renormalization-group equations (textbook, recalled): QCD and the universal parts of Yukawa
running multiply every quark mass in a family by the same factor and cancel in Q; only flavour-dependent Yukawa terms change ratios:
16 pi^2 d ln(y_t / y_c) / d ln mu = (3/2) (y_t^2 - y_c^2) ~ (3/2) y_t^2, and 16 pi^2 d ln(y_b / y_s) / d ln mu ~ (3/2)(y_b^2 - y_t^2)
(b aligned with t, V_tb ~ 1; CKM mixing neglected). y_t, g1, g2, g3 run at one loop from M_Z.

## Inputs
v226's MSbar-at-M_Z masses (u 1.23 MeV, c 0.620 GeV, t 168.26 GeV; d 2.67 MeV, s 53.16 MeV, b 2.839 GeV); g1 (SM norm.) 0.357,
g2 0.652, g3 1.221, y_t(M_Z) = sqrt2 m_t / v with v = 246.22 GeV.

## Criteria
- R1 (graded at ONE scale, fixed now): the grain scale, mu = 1.2e19 GeV (Planck). PASS for a family if |Q - 2/3| < 0.01 there, with
  positive roots or any one-negative pattern.
- R2 (reported only): Q at 1e3, 1e10, 2e16 GeV - no scale picked after the fact.
- Expectation: FAIL. The up family's m_t/m_c grows with scale (Q_u moves further above 2/3); the down family's m_b/m_s falls by
  ~10-15% (Q_d drops by ~0.01) - nowhere near the 0.08 needed.

## Recorded limits
One loop; CKM neglected; light-quark Yukawa terms neglected; thresholds above M_Z ignored; no new physics between M_Z and the grain scale.
