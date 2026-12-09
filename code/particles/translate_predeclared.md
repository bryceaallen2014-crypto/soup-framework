# 2D->3D translation cost (Bekenstein-saturating hadrons) — pre-declared (2026-12-07)
Idea (Bryce): hadron mass is the energy cost of translating 2D lattice bits into 3D; quarks are where the lattice shows.
Rule: N_bits = 2*pi*M*R / (hbar c ln2), i.e. M = N_bits * hbar c ln2 / (2 pi R), R = measured rms charge radius.
Disclosed peeks before hashing: proton ~36 bits, pi+ ~4 bits (so T1 is expected to fail; declared anyway, not changed).
Sample (all hadrons with a positive measured charge radius in PDG 2024): p 0.8409 fm, pi+ 0.659 fm, K+ 0.560 fm,
Sigma- sqrt(0.61) = 0.781 fm. Masses PDG.
T1 counting: bits per quark (N/n_q) equal across all four within 10% of their mean. PASS/FAIL.
T2 integers: every N within 0.15 of a whole number (chance ~30% each, ~1% all four). PASS/FAIL.
T3 per-quark rule fixed from proton: b = round(N_p/3); predict M = n_q*b*hbar c ln2/(2 pi R) for pi+, K+, Sigma-;
   PASS if all within 10%.
Not scored: neutron (negative charge radius squared).
