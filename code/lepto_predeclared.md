# v279 pre-registration: can the reflection seesaw (v278) produce the matter excess through leptogenesis? (numerics)
Filed 10 Dec 2026 before computing. Follows v278 (heavy-neutrino matrix M_R = M P, P a reflection of the triangle; Dirac Yukawa ~ the
circulant H; light Majorana phases all zero; heavy masses exactly degenerate). Observed baryon-to-photon ratio eta_B = 6.1e-10.
No new literature; standard resonant-leptogenesis formulae recalled (Pilaftsis & Underwood 2004 style):
eps_i = sum_{j != i} Im[(h_ij)^2] / (h_ii h_jj) x (M_i^2 - M_j^2) M_i Gamma_j / ((M_i^2 - M_j^2)^2 + M_i^2 Gamma_j^2), h = Y^dag Y in the
heavy-mass basis, Gamma_j = h_jj M_j / (8 pi); eta_B ~ 0.0096 x sum eps_i kappa_i, washout K = m_tilde / 1.08e-3 eV, kappa ~ 0.3 / K^1.16
(strong washout; order-of-magnitude).

## Criteria
- L1 (CP source): the exact structure has degenerate heavy states; lift the degeneracy with a small REAL symmetric splitting (no new
  phase: the only CP phase in Gyre's lepton sector is the circulant's delta_nu). Compute the CP-odd invariants Im[(h_ij)^2] in the
  heavy-mass basis for many random real splittings. PASS if they are nonzero (> 1e-6 of h_ii h_jj) for generic splittings.
  Expectation: uncertain, leaning FAIL - the light Majorana phases vanish exactly (v278), which hints the reflection structure is
  CP-even.
- L2 (size): if L1 passes, scan the splitting size (relative 1e-16 - 1e-1, random real directions) for the maximum eta_B with
  M = 6.1e14 GeV (Yukawa 1 at the heaviest state). PASS if eta_B >= 6.1e-10 is reachable.
- L3 (consequence): if L1 fails, leptogenesis needs a NEW CP phase in the heavy sector (an extra input) - recorded; the matter excess
  stays open (or goes back to knot handedness, B2, Dec 6).

## Recorded limits
Order-of-magnitude washout; flavour effects ignored; real splittings only (by design: no new phases); one normalisation of the Yukawa.
