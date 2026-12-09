# v199 pre-registration: three generations from three-state grains with the half-swap gate (Koide relation), paper
Date 2026-12-09 18:00. Claude under delegation.
DISCLOSURE (look-elsewhere): I noticed the link to Koide's relation BEFORE writing this file. The gate (sqrt SWAP, chosen 9 Dec for R4,
unrelated) came first; the mapping below was chosen after noticing. Treat a pass as WEAK evidence.
Model: the three generations are the three states of a spin-1 grain. The layer's sqrt-SWAP gate gives per tick a stay amplitude of
magnitude 1/sqrt2 and a swap amplitude of magnitude 1/sqrt2; C3 symmetry splits the swap equally between the other two states
(|b| = 1/2 each, keeping the norm). The square roots of the masses are the eigenvalues of the circulant a I + b P + b* P^-1:
sqrt(m_k) = a + 2|b| cos(delta + 2 pi k / 3). Koide's Q = (sum m)/(sum sqrt m)^2 = 1/3 + 2|b|^2/(3 a^2) = 2/3 exactly.
T1 PASS if the charged-lepton Q is within 2 sigma of 2/3 (masses: PDG; tau 1776.93 +- 0.09 MeV).
T2 record delta (not predicted). T3 record quarks and neutrinos (Koide is known to fail for quarks): if the model claims all fermions, FAIL.
Also checked here (found while preparing): LAYER_MODEL labels SWAP as theta = pi/2 for exp(-i theta sigma.sigma/4); the correct value
is theta = pi, so sqrt SWAP is theta = pi/2 (not pi/4) and J = (pi/2) E_grain. Consequence for v181/v182 recorded, not scored.
