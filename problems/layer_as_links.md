# v209: the 2D layer as causal links across horizons (pre-registered, code/layerlinks_predeclared.md): PARTIAL - a real fork
C1 PASS: Dou and Sorkin (2003) count causal links crossing a black-hole horizon and find a number proportional to the area: the links
   behave as "horizon atoms". The gyre's "one bit per grain area on horizons" then has an origin in the bulk grains themselves.
   Principle 2 ("translation happens on horizons") reads naturally: information flows along links, and links crossing a horizon are
   where 3D meets 2D.
C2 PASS: no lattice, so no honeycomb warping, so v193's direction-dependent-speed problem disappears instead of needing suppression.
C3 FAIL as a free swap: two passing results rest on the honeycomb and three-state grains:
   - v189 S2 (Dirac structure from honeycomb sublattices). Spin 1/2 still survives via route S1 (Skyrme/Hopf knots as fermions).
   - v199 Koide 2/3 from three-state grains with the half-swap gate. This has no counterpart in a link picture.
Reading: there are two consistent soups, and the choice is a judgement call:
   Gyre L (links): one kind of grain; Lorentz-safe by construction; horizon entropy from links; loses the Koide lead.
   Gyre H (honeycomb): keeps the Koide lead; needs the horizon layer to be a separate structure whose lattice effects never reach the bulk.
Not decided here (a fork for the user).

## v218 (pre-registered, code/forkbh_predeclared.md, SHA 788930a0...; code/forkbh.py): the fork becomes a data question - PARTIAL
- Gyre H: a honeycomb horizon of three-state grains gives equal area steps dA = 4 ln 3 l_P^2 (alpha = 4.394, Bekenstein-Mukhanov k = 3).
  Gyre L: Poisson-sprinkled links give N +- sqrt(N) links per area: no sharp ladder, plain GR ringdown.
- F1 PASS (weak): LIGO-Virgo quantised-ringdown fit (Laghi et al. 2021) alpha = 15.6 +20.5 -13.3 contains 4.394; data do not yet prefer
  quantisation over GR (log odds 0.1 +- 0.6).
- F2 record: Hod (1998) got the same 4 ln 3 from GR's own highly damped quasinormal modes (Bohr correspondence); Dreyer used it for loop
  quantum gravity's j = 1 (three-state) choice. Contested: Maggiore (2008) reinterprets to 8 pi; Kerr modes do not give ln 3.
  The gyre's three states land on that number with no tuning - a coincidence worth noting, not evidence.
- F3: Schwarzschild lines at spacing M omega = 0.0437; the 220 mode (0.3737) sits at n = 8.55, between lines, with ~4 lines inside its width.
  The observable signature (reflection/echoes) depends on the line-width model.
- F4 decision rule (fixed now): a future fit excluding 4.394 kills H's horizon layer; alpha = 4.39 +- few % kills L; decisive GR kills H.
  Laghi et al.: ~20 GW150914-like events at design sensitivity probe alpha at the few-% level (O4/O5 era).
Reading: the fork no longer needs a judgement call; it waits on ringdown data. Note: binary horizon bits would give 4 ln 2, distinct.

### v218 caveat (literature update, 2026-12-09)
Coates, Volkel & Kokkotas (2022, arXiv:2201.03245) argue the Bekenstein-Mukhanov line spectrum is washed out during and after mergers,
so area quantization need not give ringdown echoes; Abedi (2023) finds no Boltzmann-echo evidence in GWTC-1..3. If they are right, F4's
ringdown route cannot decide the fork: a GR-like ringdown would NOT kill H. Downgrade F4: "GR ringdown kills H" holds only under the
Foit-Kleban sharp-line assumption. Fork status: H keeps its sharp number (4 ln 3) but the cleanest test may be unobservable; look for a
non-merger probe (e.g. tidal heating suppression, Agullo et al. 2021, or Hawking-spectrum lines - not accessible). Still a judgement call
until such a probe is found.

### Fork thread finished (2026-12-09, literature, no new claim): PARKED until LISA / third-generation detectors
- Merger-independent probe found: with area quantization, tidal heating vanishes for high-spin black holes during the inspiral
  (Datta & Phukon 2021, arXiv:2105.11140; Agullo et al. 2021). A measured non-zero tidal heating would kill gyre H.
- Current data: first LVK tidal-heating constraints (Chia, Zhou, Ivanov 2024, arXiv:2404.14641) give -13 < H0 < 20 (90%), no detection;
  zero is allowed, so H survives and nothing separates H from L yet.
- Decision: the fork is parked with two recorded kill routes for H: (1) sharp-line ringdown (contested: may wash out),
  (2) tidal heating in EMRIs / high-spin inspirals (LISA, Einstein Telescope). Meanwhile L vs H stays a design choice for the user.

## DECISION (user, 2026-12-09 21:08): fork LH1 resolved on design grounds - gyre H ADOPTED
The horizon layer is a honeycomb of three-state grains (grain spacing 2 sqrt(ln 3) l_P = 2.096 l_P, C22).
Kept: Koide Q = 2/3 for charged leptons (v199), black-hole area step 4 ln 3 (v218). (Correction, v223: the honeycomb Dirac route to
spin 1/2, v189 S2, is NOT available while F3 holds; spin 1/2 comes from Finkelstein-Rubinstein, S1.)
Owed by H: (1) the layer's lattice must not reach the bulk - DISCHARGED under F3 by v223 (binds again only if F1 reopens);
(2) chirality needs an extra escape from doubling (C21, R3).
Gyre L (causal links) is ARCHIVED as the fallback, not deleted: it is revived automatically if LISA / Einstein Telescope tidal-heating
or ringdown data exclude an area step of 4.39 Planck areas, or find decisively GR-like absorption (v218 F4, layer_as_links caveats).
Bulk grains stay random spacetime events (v207, C19): the honeycomb is the horizon layer only, not the bulk.

## v229 (pre-registered, code/qutrit_predeclared.md, SHA b88c35e2...; code/qutrit.py): branch H's qutrit ledger stores entanglement - PASS
The storage half of the v127-v130 bridge, rerun with branch H's three-state units (the steering half was dropped by F3/v223).
- U1 PASS: three-qutrit code [[3,1,2]]_3 (Cleve-Gottesman-Lo; Almheiri-Dong-Harlow's toy). One physical qutrit: I(R:q) = 0 (1e-16);
  any two: 2 ln 3 = 2.1972 (all the information). Two linked logical qutrits: CGLMP = 2.87293 from patch-local measurements, equal to
  the unencoded value (local bound 2).
- U2 PASS: a link costs exactly ln 3 = 1.0986 nats - one honeycomb cell, the same unit as the 4 ln 3 area step (C22).
- U3 PASS: AME(4,3) perfect tensor verified; chain of three, 8 boundary qutrits: entropy = (min cut) x ln 3 on all 56 contiguous arcs.
- U4 PASS: 20 random unitaries on Alice's patch change Bob's state by at most 8e-17.
Disclosure: two pre-result fixes to the CGLMP code (a mis-assembled term list; Bob's two phase settings swapped), both calibrated on the
known unencoded value 2.8729 before any criterion was judged; criteria unchanged.
Reading: with three-state cells the ledger does the same bookkeeping the qubit toy did - entanglement = minimal cut x ln 3, Bell-violating
correlations readable patch by patch, no signals. Standard quantum information, expected; it shows branch H is not worse off, not that the
gyre's horizon IS such a code.


## v265 (pre-registered, code/tidalfore_predeclared.md, SHA on file): when can tidal heating decide branch H? - PASS (forecast)
(code/tidalfore.py, tidalfore.json; literature disclosed in the pre-registration)
- B1: branch H's absorption lines (spacing 0.0437/M, width set by the Hawking lifetime, Gamma M ~ 1-2.5e-3) absorb only 4-9% of what a
  classical horizon absorbs. Branch H therefore predicts tidal heating suppressed by >= 91%: testable.
- B2-B3: a 3-sigma decision needs sigma(H) <= 0.30. LVK O1-O3 (-13 < H0 < 20) gives 0.09 sigma; O5 (my estimate) ~0.3 sigma - no.
  One loud high-spin binary in Einstein Telescope or Cosmic Explorer (sigma ~0.01): ~90 sigma. One LISA EMRI (reflectivity bound
  1e-3 - 1e-4): ~900-9000 sigma.
- B4 (scope): decisive for high-spin inspirals; not for low spins or the merger phase; and not if real line widths far exceed the
  Hawking lifetime width (H must then say why).
Meaning: branch H stands or falls with the first loud high-spin 3G event or the first LISA EMRI (late 2030s). A measured tidal heating
consistent with GR kills H and revives branch L (causal links).


## v267: tension with CosMIn (see problems/dark_energy_meaning.md)
Branch H's trit cell puts the CosMIn budget at mu = 1.27 (allowed <= 1.042): with Gyre's Dec 6 rule W1, H cannot fix Lambda through
CosMIn. Either Lambda stays an input under H, or LH1 is revisited (bits fit). DECIDED (user, 10 Dec 17:28): keep H; Lambda an input.


## v270 (pre-registered, code/linewidth_predeclared.md, SHA on file): spin and branch H's line widths - PARTIAL; v265 restated
(code/linewidth.py, linewidth.json; literature disclosed: Hod 2019, Coates et al. 2019, Datta & Phukon 2021 width fit)
- Spin widens branch H's lines and narrows their spacing. Share of classical tidal heating that H still absorbs: 6% (a = 0),
  10% (0.5), 18% (0.7), 28% (0.8), 70% (0.9), 100% for a >= 0.93 (lines blended: H looks like an ordinary horizon).
- Graded (bar: >= 80% suppression): all three of v265's deciding cases FAIL - 3G spins 0.8 (72%), LISA a = 0.9 (30%), a = 0.99 (0%).
- Reported, not graded: with v265's forecast precisions the separations are still ~72 sigma (3G, 0.8) and ~300 sigma (LISA, 0.9),
  but zero for a = 0.99.
Pause and analyse.
- Diagnosis: v265 used the Schwarzschild width and called the test decisive "for high spins"; spin is exactly where H's lines blend.
- Possible fixes: restrict the claim to spins below ~0.9 (cleanly below ~0.73); choose events with measured moderate spins; ringdown
  and echoes are separate, merger-phase probes (contested, Coates et al. 2022).
- Questions for you: none.
- Decision: branch H's prediction is restated with its spin window. Still decisive with one moderate-spin 3G binary or one EMRI around
  a black hole with a <~ 0.9; silent for rapidly spinning holes. v265's "high-spin" wording withdrawn.


## v271 (pre-registered, code/spincensus_predeclared.md, SHA on file): spin census - PASS for 3G, model-dependent for LISA
- Stellar black holes (GWTC-4.0): the faster-spinning hole in each binary peaks at spin 0.35, 99th percentile 0.92 - about 99% spin
  below 0.9, inside branch H's testable range. The most useful window (strong suppression, measurable heating) is roughly 0.5-0.85,
  and the distribution reaches it: Einstein Telescope / Cosmic Explorer will test H routinely.
- Massive black holes (LISA): if most spin near-maximally (model "a98", a ~ 0.98), LISA cannot see H. X-ray data find many rapid
  spinners (biased to bright AGN) but hint at slower spins below 2e6 Msun - LISA's mass range. LISA's own EMRI spins will tell.
Meaning: prediction 6's main decider is 3G (late 2030s); LISA is a bonus if its hosts spin moderately.
