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

## v202 (pre-registered, code/delta_predeclared.md): derive the Koide phase delta - FAIL
Fitted delta class value 0.2222 rad (2/9). Candidates (class value; resulting e, mu, tau masses with the same overall scale):
- D1 sqrt-SWAP relative phase -pi/2: 0.524 -> 15.9, 314, 1553 MeV. FAIL (electron 31x too heavy).
- D2 split per neighbour -pi/4: 0.785 -> 42, 586, 1255 MeV. FAIL.
- D3 honeycomb loop phases pi/3, 2pi/3: give two equal masses. FAIL.
- Note: every geometric or gate phase comes as a multiple of pi; 2/9 rad is not one. The electron mass is extremely sensitive to delta
  (it sits near a zero of sqrt m), so delta must be known to ~1e-4. 2/9 = Q/3 is numerology without a mechanism (recorded, not tested).
Conclusion: the three-state structure fixes the 2/3 but not the phase; the electron/muon/tau masses need one input angle. Thread closed.

## v226 (pre-registered, code/quarkkoide_predeclared.md, SHA 99b794ec...; code/quarkkoide.py): quarks and the three-state Koide rule - FAIL
User's long-shot question: can three-state grains say anything about quarks?
- Mass sets: PDG 2024 (u, d, s at 2 GeV; c, b at their own mass; t direct) and Huang-Zhou 2021 MSbar at M_Z (one common scale).
- K1 FAIL: (u,c,t) Q = 0.849 (PDG) / 0.888 (M_Z); (d,s,b) 0.731 / 0.748. Both far from 2/3 in both sets. Leptons: 0.66666 (sanity).
- K2: only (c,b,t) lands within 0.01 of 2/3 (0.669), and only in the mixed-scheme set; at one common scale it does not. The reported
  (s,c,b) triplet is within 0.01 in neither set used here. Null model: a log-uniform random 6-mass spectrum puts at least one of its
  20 triplets within 0.01 of 2/3 in 37% of trials, so a single near-hit is expected by chance.
- K3: the soup's gate relates generations of one particle type; mixed-charge triplets have no soup reason, and none survives anyway.
Pause and analyse: quarks carry colour (a three-state label of their own) and get large mass corrections from the strong force, so an
equal-amplitude generation gate need not show up in their masses at any single scale. That is a possible story, not a test.
Verdict: the three-state Koide result is leptons-only; quark masses stay inputs.
