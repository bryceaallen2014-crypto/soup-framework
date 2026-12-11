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
- K3: the gyre's gate relates generations of one particle type; mixed-charge triplets have no gyre reason, and none survives anyway.
Pause and analyse: quarks carry colour (a three-state label of their own) and get large mass corrections from the strong force, so an
equal-amplitude generation gate need not show up in their masses at any single scale. That is a possible story, not a test.
Verdict: the three-state Koide result is leptons-only; quark masses stay inputs.


## v264 (pre-registered, code/koidephase_predeclared.md, SHA on file): is the phase exactly 2/9? - FAIL; phase stays an input
(code/koidephase.py, koidephase.json, koidephase_posthoc.py)
- Gauge-invariant form: in the circulant H = a + b S + b* S^-1 the phase delta = arg(b) is the flux through the three-state loop,
  Phi = 3 delta. The observation "delta = 2/9" is "Phi = 2/3 rad", the same number as Q, which has no mechanism.
- K1 FAIL: imposing Q = 2/3 exactly, the electron and muon masses alone fix delta = 0.2222220471 +- 0.0000000004, which is 1.75e-7
  below 2/9 (450 sigma). Q = 2/3 and delta = 2/9 cannot both be exact.
- K2: Q = 2/3 predicts m_tau = 1776.969 MeV (PDG +0.4 sigma, Belle II -0.9 sigma). delta = 2/9 with r = sqrt 2 misses m_e by 1e-5.
- K3 FAIL: Gyre-structured phases - fractional-charge Aharonov-Bohm fluxes (0, 2.09, 4.19 rad), Berry phases of the Q = 2/3 cone
  (0.92, 1.84 rad), a third of that cone (0.613 rad, closest, 8% off) - none gives 0.6667 rad.
- Post hoc (not graded): if delta = 2/9 is exact and Q floats, m_tau = 1776.9665 MeV; if Q is exact, 1776.9690 MeV. Deciding which
  is exact needs the tau mass to ~1 keV; today it is known to 90 keV.
- Disclosed: the first run swapped the electron and muon labels (found the mirror root); fixed before grading.

Pause and analyse.
- Diagnosis: the three-state structure fixes the magnitude ratio (Q = 2/3) but nothing in Gyre produces a loop flux that is a
  rational number of radians; the observed value is also not exactly 2/9 if Q is exact, so "2/9" is an approximation to explain,
  not a target to hit exactly.
- Possible fixes: (1) a dynamical phase (energy x time in grain units) - needs a Gyre time scale for the three-state cycle;
  (2) radiative origin - a small correction (1.75e-7 / 0.222 = 8e-7 relative) on top of an exact 2/9, which would need its own
  mechanism; (3) accept the phase as an input.
- Questions for you: none.
- Decision: close the Koide phase thread (v202, v264): the phase is an input, now with a sharp statement of what it is (a loop flux
  of 0.6667 rad) and of what it is not (exactly 2/9 together with exact Q = 2/3).


## v266 (pre-registered, code/numass2_predeclared.md, SHA on file): v200's neutrino masses against 2026 data - PASS (narrow)
(code/numass2.py, numass2.json; data disclosed: JUNO 2026, DESI DR2 Results IV; v200's rule rebuilt - its code was not saved)
- With JUNO's 2026 splittings the sign-flip variant gives m1 = 0.36 meV, m2 = 8.60 meV, m3 = 50.09 meV, sum 0.05905 +- 0.00026 eV.
- DESI DR2 (LambdaCDM, 95%): below the headline 0.0592 eV limit by 0.15 meV - PASS, barely. The stricter combination without
  Lyman-alpha full shape (< 0.0565) excludes it, but that bound sits below the normal-ordering floor itself (0.0587), so it is a
  tension between cosmology and oscillations, not with this model.
- Normal ordering, which the variant needs, is now favoured (JUNO + accelerators >= 2.1 sigma, Bayes factor 10.2; DESI excludes
  inverted ordering at > 3 sigma).
- Not distinct: the sum is only 0.37 meV above "m1 = 0"; foreseeable cosmology reaches 10-20 meV. Neutrinoless double-beta decay
  m_bb = 1.2-3.9 meV (next generation reaches 10-20 meV); m_beta = 8.8 meV.
Meaning: the prediction survives, but its testable content is generic - normal ordering with a nearly massless lightest neutrino.
The real risk is shared: if LambdaCDM cosmology settles below ~0.0587 eV, every normal-ordering model fails together.


## v269 (pre-registered, code/signflip_predeclared.md, SHA on file): the neutrino "sign flip" is native - PASS
(code/signflip.py, signflip.json)
- S1: in the three-state circulant, masses are the squares of its eigenvalues lambda_k = M (1 + sqrt2 cos(delta + 2 pi k / 3)). With
  signed eigenvalues, Q = 2/3 holds identically (sum lambda = 3M, sum lambda^2 = 6 M^2). The signed root IS the circulant's quantity;
  the sign of a fermion mass can be removed by a chiral phase. v200's "unexplained sign" is withdrawn.
- S2: one phase reproduces all three v266 neutrino masses (to 1.4e-11) with exactly one negative eigenvalue.
- S3: the phase circle splits into windows (mod 2 pi/3): all three eigenvalues positive within pi/12 of a multiple of 2 pi/3, one
  negative elsewhere. Charged leptons (delta_e = 0.2222) sit inside the all-positive window, 0.040 from its edge - where the electron
  eigenvalue vanishes, which is why the electron is so light. Neutrinos sit in the one-negative window.
- S4 (not graded): delta_nu - delta_e mod 2 pi/3 = 1.395. Post hoc, using the spectrum's delta -> -delta symmetry: 0.2553 vs pi/12 =
  0.2618 (-2.5%), i.e. Brannen's delta_nu ~ delta_e + pi/12 holds approximately. Observation only (look-elsewhere), not claimed.
Meaning: one circulant rule covers both lepton families; they differ only in which phase window they occupy. Both phases are inputs.


## v272 (pre-registered, code/edge_predeclared.md, SHA on file): is the electron's near-edge phase a coincidence? - no; closed
(code/edge.py, edge.json)
- Near the window edge the electron's eigenvalue is proportional to the distance from the edge, and its mass to the square of it. So
  m_e/m_tau ~ 3e-4 needs a phase only 0.040 (2% of the period) from the edge.
- A random phase lands that close 7.7% of the time (E1); the neutrinos' lightest state is ordinary (37%, E2).
- Decision (rule fixed in advance): nothing to explain. The charged-lepton mass hierarchy is not fine-tuned once written as a phase;
  no formula for the offset will be sought.


## v273 (pre-registered, code/quarksign_predeclared.md, SHA on file): signed roots for quarks - FAIL; quark thread closed
(code/quarksign.py, quarksign.json; v226's mass sets)
- With one negative root (the neutrino-style window), every quark pattern misses 2/3 by at least 0.155: flipping the lightest root
  moves Q further from 2/3 (u,c,t 0.86-0.90; d,s,b 0.82-0.83), flipping a heavier root overshoots (1.13-1.53).
Pause and analyse.
- Diagnosis: the r = sqrt2 circulant (Q = 2/3 for any signs) cannot fit quark masses; quarks would need a different amplitude r.
- Possible fixes: a quark-specific r (an extra input, not a derivation); colour or strong-force corrections to the masses
  (scheme-dependent, untested here).
- Questions for you: none.
- Decision: close the quark thread. The three-state Koide rule, with phase windows, covers leptons only (v226, v273).


## v274 (pre-registered, code/quarkrun_predeclared.md, SHA on file): quark masses run to the grain scale - FAIL
(code/quarkrun.py, quarkrun.json) The strong force scales every quark mass in a family by the same factor, so it cancels in Q; only
the top-quark Yukawa coupling changes ratios. From M_Z to 1.2e19 GeV: m_t/m_c x1.14, m_b/m_s x0.875. At the grain scale (the one
scale graded, fixed in advance): Q_u = 0.894, Q_d = 0.736 - nearest 0.069 from 2/3. Running moves the down family toward 2/3 by only
0.012 and the up family away.
Decision: the strong-force / running route is closed. Quark masses stay inputs (v226, v273, v274).


## v276 (pre-registered, code/chargeq_predeclared.md, SHA on file): electron and proton charges - PARTIAL (conditional derivation)
- Gyre's compact twist field makes every charge a whole multiple of one unit (v234-v236), so the electron/proton ratio is rational.
- Anomaly cancellation (required by the v224 chirality route, with three right-handed neutrinos) fixes the charges only up to shifts by
  B - L and family lepton-number differences: hydrogen stays exactly neutral, but neutrons and neutrinos could carry a tiny charge.
- A Majorana mass for the right-handed neutrinos (allowed by v224, keeps its Z4) removes that freedom: then the proton's charge is
  exactly minus the electron's and the neutron is exactly neutral (Babu & Mohapatra 1989-90).
- Gyre allows Majorana masses but does not require them. Data agree with exact neutrality (< 1e-21 e).
Pause and analyse.
- Diagnosis: exact charge matching is derived only conditionally; the missing piece is a reason for Majorana neutrinos.
- Possible fixes: a Gyre reason for Majorana masses (e.g. if the three-state circulant's signed eigenvalues (v269) are physical Majorana
  phases, not removable signs) - not established.
- Questions for you: none.
- Decision: record "charge equality <=> Majorana neutrinos" as Gyre's statement. Test: neutrinoless double-beta decay (out of reach for
  v266's tiny m_bb) or any nonzero neutron charge (would refute the Majorana option).


## v277 (pre-registered, code/majorana_predeclared.md, SHA on file): does the circulant require Majorana neutrinos? - FAIL (points to Dirac)
User strongly expects Majorana neutrinos and asked for a thorough test. (code/majorana.py, majorana.json)
- Gyre's fitted neutrino circulant has a complex phase, so it is Hermitian but not symmetric. A Majorana mass term keeps only the
  symmetric part of a mass matrix.
- M1: the circulant as the Majorana mass - its symmetric part always has two equal eigenvalues, so two neutrinos would have exactly the
  same mass (measured splittings differ): FAIL.
- M2: simplest seesaw (heavy Majorana mass the same for all three) - masses lambda_0^2 and lambda_1 lambda_2 twice: degenerate again, FAIL.
- M3: seesaw with a three-state heavy Majorana matrix (3 extra parameters): still no fit, and it would predict nothing: FAIL.
- M4: the Dirac reading (v269) fits exactly, with unobservable signs.
Pause and analyse.
- Diagnosis: the three-state rule needs a complex phase to split all three masses; Majorana symmetry erases that phase's effect.
  So, within Gyre, Majorana neutrinos would need structure outside the three-state rule.
- Consequence for v276: exact charge equality was derived only for Majorana neutrinos. Gyre's own neutrino structure points to Dirac, so
  the exact neutrality of matter (< 1e-21 e) is now an OPEN problem for Gyre.
- Not a verdict on nature: neutrinoless double-beta decay decides. If it is seen, Gyre's neutrino circulant needs revision.
- Questions for the user: (a) accept the Dirac reading and treat neutrality as open; (b) keep Majorana as a stated belief and mark the
  neutrino circulant as incomplete; (c) look for a different Majorana structure (a new variant - must be justified first).
- Decision pending the user. Until then the record says: the circulant points to Dirac; neutrality unexplained.
- DECIDED (user, 10 Dec 2026 18:49, fork NU1): Gyre ADOPTS Majorana neutrinos (option 1 after the gains/costs review).
  Gains: exact neutrality of matter derived (q_p = -q_e, q_n = 0; v276, now conditional only on this adopted fork); seesaw explains why
  neutrinos are light (heavy right-handed neutrinos, v224 content); leptogenesis reopened as the route to the matter excess (X3's veto
  rested on the bit-ledger inflation scale, dropped with v267); consistent with v224's Spin-Z4.
  Costs: the three-state rule no longer covers the neutrinos as it stands (v277: Majorana readings give a degenerate pair) - the neutrino
  mass structure is marked INCOMPLETE; the heavy-neutrino mass matrix is new input unless a three-state structure for it is found;
  v266's sum (0.0591 eV) needs re-deriving.
  Untouched: light and charge, 0.209 deg (strengthened by exact quantization), snowglobe, branch H, quarks, Lambda.
  Testable: neutrinoless double-beta decay must exist (rate unknown until the neutrino structure is rebuilt).
  Next in this thread: a three-state structure for the heavy-neutrino matrix that restores lepton unification (justify on paper first);
  leptogenesis viability check.


## v278 (pre-registered, code/reflect_predeclared.md, SHA on file): Majorana neutrinos keep the three-state rule - PASS
(code/reflect.py, reflect.json)
- Idea (justified on paper before computing): a Majorana mass pairs a particle with its antiparticle. On the three-state cycle the mode
  that winds one way pairs with the mode that winds the other way - that pairing is a REFLECTION of the triangle (swap states 1 and 2).
  So the heavy (right-handed) neutrino mass matrix is M times a reflection: symmetric, real, no new number except the scale M.
- Result: the light Majorana masses come out exactly as v269's lambda_k^2 (to 2e-14), Q = 2/3 holds, and the sum is 0.05905 eV as in v266.
  All three reflections work. Heavy neutrinos all have the same mass M; M = 6.1e14 GeV if the Yukawa coupling is 1 for the heaviest state.
- Majorana phases come out zero; neutrinoless double-beta decay m_bb = 1.7-3.9 meV (Dirac CP phase free) - below next-generation reach.
- Known gap (unchanged): lepton mixing (PMNS) is not produced by the circulants; it remains unexplained.
Meaning: fork NU1's cost is repaired. One three-state rule covers charged leptons and Majorana neutrinos; the neutrino mass structure is
no longer "incomplete". Remaining open: lepton mixing; a splitting of the heavy masses for leptogenesis.


## v279 (pre-registered, code/lepto_predeclared.md, SHA on file): leptogenesis from the reflection seesaw - PARTIAL
(code/lepto.py, lepto.json; post hoc diagnostic lepto_posthoc.py, labelled as such)
- The exact reflection structure conserves CP: splittings of the heavy masses that keep the reflection symmetry give no CP violation
  (< 1e-15). CP violation appears only when the reflection is broken, in proportion to the breaking (~0.5 x its size).
- Graded L1 (CP for generic splittings, median over sizes 1e-16 - 0.1) failed (median 1.1e-9); L2 (can the observed excess be reached)
  passed (up to 7.6e-5 vs 6.1e-10 needed).
- The observed matter excess needs the reflection broken by >= ~0.6% of the heavy mass (M ~ 6e14 GeV, resonant regime, strong washout).
Pause and analyse.
- Diagnosis: the same symmetry that makes the three-state rule work for Majorana neutrinos (v278) forbids CP violation in the heavy
  sector; the matter excess needs that symmetry to be slightly imperfect.
- Possible fixes: a reason in Gyre for a ~1% breaking of the reflection (e.g. the circulant's own phase delta, or the charged-lepton
  sector); or the matter excess from another source (knot handedness, B2, Dec 6).
- Questions for you: none.
- Decision: leptogenesis is ACCOMMODATED (one new small parameter, reflection breaking >= 0.6%), not predicted. Recorded under NU1.


## v280 (pre-registered, code/radbreak_predeclared.md, SHA on file): quantum corrections and leptogenesis - FAIL (a hidden symmetry)
(code/radbreak.py, radbreak.json)
- Quantum corrections from the grain scale down do break the reflection (0.025% at Yukawa 0.1 up to 1.7% at Yukawa 1), but they carry no
  CP violation at all: the CP-odd invariants are ~1e-28 and the matter excess stays below 1e-30 for every Yukawa tried.
- Reason (exact): Gyre's lepton circulant satisfies H* = P H P. Complex conjugation (CP) acts on it exactly like the triangle reflection.
  So the three-state lepton sector has an exact GENERALIZED CP symmetry - CP combined with the reflection - which the reflection seesaw
  and all its quantum corrections respect. That is also why the Majorana phases came out zero (v278).
- Cost noted: the corrections shift the light masses by 0.1% (Yukawa 0.05) to 25% (Yukawa 1).
Pause and analyse.
- Diagnosis: the lepton sector cannot make the CP violation that leptogenesis needs; this is a symmetry, not a small number.
- Possible fixes: an explicit breaking of the generalized CP from outside the three-state lepton sector (an input); the matter excess
  from the quark sector or the knots (B2, Dec 6); or a reason the generalized CP is broken at the grain scale.
- Questions for you: none.
- Decision: the ~1% breaking has no Gyre origin; leptogenesis needs an explicit input. Recorded under NU1.
- Observation only (not claimed): in the literature, a generalized CP of this kind (the "mu-tau reflection") predicts maximal theta23 and
  delta_CP = +-90 deg. In Gyre the reflected pair would be e and mu in the charged-lepton basis, and lepton mixing is not yet produced,
  so nothing is predicted - but it is the natural place to look for mixing.


## v281 (pre-registered, code/gcpmix_predeclared.md, SHA on file): lepton mixing from the generalized CP - PARTIAL
(code/gcpmix.py, gcpmix.json)
- On paper: Gyre's generalized CP (H* = P H P) maps every mass eigenstate to itself in both the charged-lepton and the neutrino sector.
  If both sectors share it, every CP phase vanishes, and the only basis mismatch that keeps it is a single real rotation angle.
- G1 PASS: the CP-odd Jarlskog invariant is zero for every angle -> delta_CP would be 0 or 180 deg (180 deg sits 0.8 sigma from today's
  fit, 212 deg; 0 deg is 5.7 sigma off).
- G2 FAIL: that one angle cannot make the observed mixing. It gets theta13 right but leaves theta12 and theta23 almost zero (-47 and
  -26 sigma).
Pause and analyse.
- Diagnosis: large lepton mixing needs a mismatch between the charged-lepton and neutrino bases that BREAKS the shared generalized CP.
  The same breaking would generally make delta_CP different from 0/180 and supply the CP violation leptogenesis needs (v280).
- Possible fixes: one outside ingredient that breaks the generalized CP between the two lepton sectors - tested next by asking whether
  a single such breaking can fit the three angles AND the matter excess together (that would be a genuine joint test).
- Questions for you: none.
- Decision: no reliable delta_CP prediction yet (the 0/180 result needs a symmetric origin of mixing, which is excluded). Recorded under
  NU1: mixing, CP phase and leptogenesis likely share one missing ingredient.


## v282 (pre-registered, code/joint_predeclared.md, SHA on file): one ingredient for mixing + matter excess - FAIL
(code/joint.py, joint.json) The only single ingredient that can reach both - a real rotation between the neutrino Dirac couplings and
the heavy reflection matrix - was fitted with 4 numbers (3 angles + Yukawa) to 5 observables. Best of 250 starts: chi2 = 2010. The mass
ratio (+2.0 sigma) and theta12 (-0.3 sigma) fit, but theta13 (-35 sigma), theta23 (-23 sigma) and the matter excess (6e-17 vs 6.1e-10)
do not; the best point is still CP-conserving.
Pause and analyse.
- Diagnosis: the three-state reflection structure keeps the neutrino mass states too close to the charged-lepton ones; one rotation
  cannot produce two large angles, a small one and CP violation together.
- Possible fixes: more ingredients (each an input) - that would be fitting, not explaining.
- Questions for you: none.
- Decision: CLOSE this line at the present level. Lepton mixing and leptonic CP violation are INPUTS in Gyre (like quark masses);
  leptogenesis needs those inputs. What Gyre does derive in the lepton sector: one three-state rule for charged leptons and Majorana
  neutrinos (Q = 2/3; v199, v269, v278), exact neutrality of matter (v276 + fork NU1), and an exact generalized CP symmetry of the masses
  (v280) that mixing must break.
