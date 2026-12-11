# v278 pre-registration: a three-state heavy-neutrino matrix that keeps the lepton rule for Majorana neutrinos (paper + numerics)
Filed 10 Dec 2026 before computing. Follows fork NU1 (Majorana adopted), v277 (circulant as Majorana mass or with M_R ~ identity gives a
degenerate pair), v269 (Dirac-reading fit lambda_k, masses lambda_k^2, Q = 2/3). No new literature.

## Paper justification (written before any computation)
A Majorana mass pairs a state with its antiparticle. In the three-state cycle the modes are windings k = 0, 1, 2 (Fourier vectors F_k);
the antiparticle of winding k is winding -k. The operator that maps k -> -k is the reflection of the triangle, P (swap states 1 and 2,
keep 0); the triangle has three reflections P_j = P S^j (the dihedral group D3 = the symmetry of the three-state cycle). So the natural
Majorana pairing on the cycle is M_R = M P_j: real, symmetric (as a Majorana matrix must be), no free parameter but its scale M.
Algebra (to be verified): P S P = S^-1 implies P H^T P = H for the Hermitian circulant H, hence with Dirac Yukawa Y_D ~ H,
m_nu = Y_D M_R^-1 Y_D^T ~ H P H^T / M = H^2 P / M, a complex symmetric matrix with singular values lambda_k^2 / M - exactly v269's masses.
Alternatives already failed (v277): M_R ~ identity, M_R ~ symmetric circulant. Look-elsewhere: the three reflections are one choice up to
relabelling; no other structure will be tried in this test.

## Criteria
- J1 (masses): m_nu = H P_j H^T has singular values lambda_k^2 (v269) to 1e-12 for all three reflections j. PASS expected.
- J2 (Majorana form): M_R and m_nu symmetric to 1e-12; heavy masses all equal M (|eigenvalues of P| = 1). PASS expected.
- J3 (restored content): Q = 2/3 for the light Majorana masses and v266's sum 0.05905 eV recovered unchanged. PASS expected.
- J4 (seesaw scale, reported): M for a Dirac Yukawa normalised so that y = 1 at the heaviest state: M = v^2 lambda_max^2 / m3.
- J5 (Majorana phases and m_bb, reported): Majorana phases implied in the mass basis of H; m_bb range with the PMNS angles taken from data
  (JUNO 2026 s12, NuFIT 6.0 s13) and the Dirac CP phase free.
- J6 (known gap, reported honestly): if the charged leptons are diagonalised by the same Fourier basis, the construction gives no lepton
  mixing by itself - mixing (PMNS) is not explained here (it was not in v269 either).
- Overall: PASS if J1-J3 pass - the three-state rule then covers Majorana neutrinos with no new parameters except the seesaw scale.

## Recorded limits
Grain basis; Dirac Yukawa assumed proportional to the same circulant; degenerate heavy neutrinos (relevant for leptogenesis: resonant
regime needs a small splitting - flagged for the leptogenesis check).
