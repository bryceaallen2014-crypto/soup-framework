# Three-colour-frame (SU(3) flag-manifold) medium, 2D string cross-sections - pre-declared (2026-12-07)
Field: three orthonormal colour lines Z_a (projectors P_a = Z_a Z_a^dag, a=1..3) at every point of the cross-section.
Energy: E = ∫ d^2x [ 1/2 sum_a tr(d_i P_a d_i P_a) + k_s sum_a (F^a_12)^2 + mu sum_a (1 - (P_a)_{aa}) ],
 F^a_12 = -i tr(P_a [d1 P_a, d2 P_a]); charges Q_a = (1/2pi) ∫ F^a, sum Q_a = 0.  Vacuum: P_a = e_a e_a^T.
Strings (charges Q): quark (0,-1,1); gluon/adjoint (-1,-1,2); sextet (0,-2,2). Initial data: embedded CP^1 hedgehogs in the (2,3) and (1,3)
 planes, then gradient minimisation (L-BFGS, orthonormality via QR of an unconstrained matrix). Lengths scaled so k_s = 1; shape setting beta = sqrt(k_s mu).
F1 Fit: beta such that E_adj/E_quark = 2.25. If unreachable over beta in [0.05, 5], FAIL.
F2 PREDICTION: E_sextet/E_quark at the fitted beta. PASS if within 10% of 2.5 (2.25-2.75).
Checks: measured charges within 0.05 of target; grid 96^2 vs 128^2 for the fitted point.
