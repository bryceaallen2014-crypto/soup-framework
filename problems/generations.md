# Three generations (started 2026-12-09 evening, Claude under delegation)
## v199 (pre-registered, code/koide_predeclared.md): three-state grains + half-swap gate -> Koide relation. PASS (weak)
- Picture: generations = the three states of a spin-1 grain; the layer's sqrt-SWAP gate mixes them with equal stay and swap
  magnitudes (1/sqrt2 each), the swap split equally between the other two states by C3 symmetry. The square roots of the masses
  are the eigenvalues of that circulant, which forces Koide's Q = 2/3 exactly.
- T1: charged leptons Q = 0.666664 +- 0.000005 (tau 1776.93 +- 0.09 MeV): 0.4 sigma from 2/3. PASS.
- T2: the remaining phase delta = 0.22223 rad, i.e. 2/9 to 4 parts in 100,000 (Brannen's known observation). Not predicted.
- T3: quarks fail Koide (up-type Q ~ 0.85, down-type ~ 0.73). The picture can only claim the charged leptons.
- Why weak: the link was noticed before pre-registration; Koide (1982) is famous and has many proposed explanations; the
  "split equally" mapping was chosen after noticing. In its favour: the gate itself was chosen on 9 Dec for an unrelated reason,
  so the 1/sqrt2 was not tuned.
- Tension with D1 (layer supplies counting, not particles): read here as the layer supplying a C3 FLAVOUR symmetry and one mixing
  amplitude to the bulk leptons, not the particles themselves. Needs a mechanism (open).
- What "three" rests on: the choice of spin-1 grains (user, 9 Dec, flagged as made after a glimpse; reason then: 1 nat ~ ln 3).
Open next: derive delta = 2/9 (or show it is an input); explain why quarks differ (strong-force corrections? different gate?);
   predict neutrino masses from the same structure (a real test: absolute neutrino masses are being measured).
## Side finding: LAYER_MODEL gate-angle label error
- For U = exp(-i theta sigma.sigma/4), SWAP is theta = pi (not pi/2); sqrt SWAP is theta = pi/2, so J = (pi/2) E_grain, twice the
  recorded value. v181: exponent 15.2 -> 30.4, xi ~ 1e13 grains, still short of 10^19.4: FAIL unchanged. v182: exponent 37.8 -> 75.6,
  xi ~ 1e33, overshoots: FAIL unchanged (and R4 is closed via QCD running anyway).
