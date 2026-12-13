# v348 unify — user's idea (13 Dec): electromagnetism and the strong force are one force, split by the 2D/3D boundary.
# Test: do the three Standard Model force strengths meet at Gyre's grain scale?

Pre-registered 13 Dec 2026 (13:10), before computing. Disclosure: one-loop numbers were shown in chat earlier today (strong ~52,
weak ~50, hypercharge ~33 at ~1e19 GeV), so the direction of the answer is already known; this run fixes the precise answer.

## Inputs (PDG, MS-bar at M_Z = 91.1876 GeV)
1/alpha_em = 127.951, sin^2 theta_W = 0.23122, alpha_s = 0.1180; top Yukawa y_t(M_Z) = 0.97.
alpha_1 (GUT-normalised hypercharge) = (5/3) alpha_em / cos^2, alpha_2 = alpha_em / sin^2, alpha_3 = alpha_s.
## Running
Two-loop Standard Model gauge running with the one-loop top Yukawa (b = 41/10, -19/6, -7; standard two-loop matrix; Yukawa
coefficients 17/10, 3/2, 2), from M_Z upward. No new particles.
## Scales
Gyre grain scale mu_g = E_Planck / 2.096 = 5.8e18 GeV (ledger cell spacing 2.096 l_P); also reported at E_Planck 1.22e19 GeV.

## Criteria
- U1 (all three meet at the boundary): at mu_g, (max - min)/min of the three 1/alpha_i <= 3%. PASS / FAIL.
- U2 (strong and weak meet near the boundary): |1/alpha_2 - 1/alpha_3| <= 2 at mu_g. PASS / FAIL.
- Reported: the three pairwise crossing scales; the extra running (delta b, uniform for alpha_1) that would make all three meet at
  mu_g; proton lifetime ~ M^4 / (alpha_G^2 m_p^5) if unification were at mu_g, vs the Super-Kamiokande bound 2.4e34 yr.
- Verdict: PASS (the user's one-force picture holds at the grain scale) if U1; FAIL otherwise.
No criterion will be changed after computing.
