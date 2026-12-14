# Three generations - brainstorm (13 Dec 2026, 19:33 CT). Gyre pinned; Sea claims + established physics only.

## Facts to explain
- Exactly three: the Z boson's width counts light neutrino types = 2.996 +- 0.007 (LEP, reanalysed 2020); a fourth heavy
  generation is ruled out by Higgs data (it would multiply Higgs production by ~9).
- The generations are COPIES: same twist, same colour, same couplings (lepton universality holds to ~0.1%) - only depth differs.
- Depth jumps (computed): e -> mu x207, mu -> tau x17; u -> c x589, c -> t x136; d -> s x20, s -> b x45.
- Charged leptons obey Koide's relation (m_e + m_mu + m_tau) / (sqrt m_e + sqrt m_mu + sqrt m_tau)^2 = 2/3 to 1e-5
  (computed 0.66666); quarks do not (0.85 up-type, 0.73 down-type). Unexplained empirical fact since 1981.
- Heavier copies retune into lighter ones (weak mixing): quark mixing small, neutrino mixing large.
- Three is the MINIMUM for CP violation in the weak force (Kobayashi-Maskawa, 1973) - the matter story's lopsided hill needs >= 3.

## Sea readings
A. Overtones of one vibration (harmonics, S3/S5b): generation n = n-th overtone. FAILS as stated: overtones go 1:2:3 or 1:4:9 and
   never stop - not x207 then x17, and not exactly three.
B. Three positions on a three-fold cycle (the three internal directions, S0a, used a second time): one knot pattern whose depth
   depends on which of three positions around a triangle it settles in, plus one phase offset. Established counterpart: writing
   sqrt(m_k) = M (1 + sqrt2 cos(delta + 2 pi k / 3)), k = 0, 1, 2, gives Koide's 2/3 EXACTLY for any delta (Brannen 2006).
   Explains "exactly three" (a triangle has three corners) and the charged-lepton relation. Open: why the amplitude sqrt2, why
   delta = 0.2222 rad for leptons, and why quarks break it (their lock / colour may distort the triangle).
C. Three different knot types (trefoil, figure-eight, ...): FAILS - ideal-knot energies (ropelengths 32.7 / 42.1 / 47.2 / 49.5)
   differ by at most 1.5x, not x207; and there are infinitely many knots, not three.
D. Three glow levels (S5d): the same piece settled at three depths of the sea. Says nothing yet about why three or the ratios.

## Assessment
B is the only reading that explains BOTH "exactly three" and a measured number (Koide 2/3 for charged leptons). Its counterpart is
established literature; what the Sea adds is a reason for the triangle (three internal directions). Testable content: no fourth
generation (already confirmed); the charged-lepton relation must keep holding as the tau mass sharpens (Koide predicts
m_tau = 1776.97 MeV from e and mu; measured 1776.93 +- 0.09). Not yet distinctive.

## Why 2/3 (13 Dec 2026, 19:45 CT) - reading B CONFIRMED by user (option 2). Algebra verified in sympy.
- With sqrt(m_k) = M (1 + a cos(delta + 2 pi k/3)): Q = 1/3 + a^2/6, so Q = 2/3 <=> a = sqrt2, for any phase delta.
- Geometric meaning: put the three square-root masses in a vector. It splits into a SHARED part (the same for all three corners,
  along (1,1,1)) and a VARYING part (the part that rotates around the triangle). Q = 2/3 <=> the vector sits at EXACTLY 45 deg to
  (1,1,1) <=> the shared part and the varying part are EQUAL in size.
- Computed: charged leptons 45.000 deg (shared/varying = 1.0000); up quarks 51.2 deg (0.80); down quarks 47.5 deg (0.92).
Sea reading (proposed S11): the shared part is the orientation-free share (the 2D side - the same in every direction); the varying
part is the oriented share (the 3D side - it depends on which corner of the triangle). Koide's 2/3 = a settled knot holds its
amplitude EQUALLY between its 2D share and its 3D share: S4e's balance ("ghost particle and dip matched, pushing equally")
applied to the three generations. Quarks are off-balance toward the oriented (3D) share - consistent with their extra colour lock
adding oriented structure (caveat: quark masses depend on the energy scale they are quoted at, so their angles are approximate).
Testable next: if neutrinos are settled knots balanced the same way, their Q is also 2/3 - which fixes the lightest neutrino mass
from the measured mass splittings (a prediction to pre-register).
