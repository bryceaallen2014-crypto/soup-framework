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

## v200 (pre-registered, code/numass_predeclared.md): neutrino masses from Q = 2/3 - plain rule FAIL; sign variant PASS (weak)
- Plain rule (all square roots positive, as for the charged leptons): NO solution for either ordering. With the measured splittings
  the largest reachable Q is 0.585 (normal) / 0.500 (inverted), short of 2/3. FAIL.
- Variant 2 (flagged; one negative square root, the lightest - this is Brannen's known neutrino version, so prior art):
  normal ordering m1 = 0.37 meV, m2 = 8.7 meV, m3 = 50.1 meV, sum 0.0591 eV; inverted ordering sum 0.104 eV.
  Against DESI DR2 + CMB (sum < 0.0642 eV, 95%): normal passes, inverted excluded. So the variant predicts normal ordering and an
  almost-massless lightest neutrino (0.4 meV), a sum right at the oscillation floor (0.059 eV).
- Caveats: the sign flip is an extra choice made to rescue the rule; the prediction sits on the floor, where any tiny lightest mass
  lands, so it is barely distinguishable from "lightest mass ~ 0". Newer DESI combinations (some below 0.059 eV) put even the floor
  under strain: if cosmology settles below 0.059 eV, every normal-ordering model including this one is in trouble.
- Reading: the Koide structure does not carry over to neutrinos as-is. Either neutrinos get their mass differently (plausible:
  they may be their own antiparticles), or the sign rule needs a reason.
