> **13 Dec 2026: Gyre is PAUSED at v349. Current work is the Sea picture - start with sea/HANDOFF.md.**

# Gyre framework: start here (handoff for a new chat, state at v349, 13 Dec 2026)

> **Name (10 Dec 2026):** formerly the "soup framework"; renamed **Gyre** after the medium's defining property, twist (light is its twist, particles its knots, 0.209 deg its rotation). Historical files (pre-registrations, registry entries, file names such as `soup_predictions_SHA256.txt`) keep the old name, because their hashes and IDs are fixed.

Repo: github.com/bryceaallen2014-crypto/soup-framework (Zenodo DOI 10.5281/zenodo.24990868)
Map: whiteboard "Gyre framework map" (claude.ai artifact 04ae5230-2881-4cc4-8cea-c07d4704953b)
Summary doc: "The Gyre Framework: A Clean Summary" (claude.ai artifact 7dT4uXX6Esa4qYgVPM3k3Q)
Both updated through v296 on 10 Dec 2026 (summary: one-pager facts + "Latest (v283-v296)" table; map: predictions, dark energy, matter excess, strong force).

## Method (unchanged)
Pre-register every test (SHA-256 in code/soup_predictions_SHA256.txt) -> run -> record in claims/build_registry.py (rebuild registry.yaml)
-> update problems/*.md, problems/open_problems.yaml, code/README_HANDOFF.md -> run tests (pytest tests) -> commit and push.
Update format: status, results, pause and analyse (on failure), to finish this thread, numbered next steps, numbered options.
Moratorium: no new principle without a failable prediction. Variant budget 3. Paper kill tests first.

## Current state at a glance (13 Dec 2026, v349; full list in CORE_MODEL.md section V5)
- Picture: twist medium on random spacetime events; baryons = knots (Skyrmions); quarks pictured as crease ends of a Y inside the knot
  (interpretation); leptons = point fields arranged by one three-state circulant rule; 2D three-state ledger (branch H) on every horizon;
  our universe = open snowglobe bubble.
- Forks decided by the user: LH1 = branch H (kept after v267); NU1 = Majorana neutrinos (10 Dec, 18:49); DE3 = adopt QCD dark energy (10 Dec, 19:47;
  switch accepted as inputs and thread closed 20:06); P-light + early slip for the matter excess (10 Dec, 20:32).
- Derived (toy level): Maxwell light + quantized charge (v235-v244, v260); 0.209 deg = alpha/2 ladder (v197, v245); Koide Q = 2/3 for charged
  leptons and (via the reflection seesaw, v278) Majorana neutrinos; exact neutrality of matter (v276 + NU1); lepton masses carry an exact
  generalized CP symmetry H* = P H P (v280).
- Inputs: alpha (= 12.5 eps^3/beta) and G (the alpha-G thread is closed: v303-v305), smoothing length (1.2e-22 - 1e-19 m; 5e-23 m without Q), lepton circulant phases (charged 0.2222, not exactly 2/9; v264),
  quark masses (v226, v273, v274), alpha_s at grain scale, QCD dark-energy switch z_q, dz_q (Lambda now Hbar, v284), twist field scale (< 7e15 GeV) and slip rate, seesaw scale
  (~6e14 GeV at Yukawa 1), lepton mixing + leptonic CP + leptogenesis CP source (v281, v282), chirality bill (v224, v268).
- Nine live predictions (problems/predictions_0209.md; 9 = S8 decides any dark-energy drift: 0.79 drain / 0.81 constant / 0.83 DE-only; 7 = dark energy constant, w = -1 (v313), rivals for any drift; 8 = spacetime
  static seen as a CMB smear by PIXIE-class if l_k 1.2e-21 - 5.0e-21 m (v314)): 0.2091 deg ladder; LiteBIRD ratio 1; radio step; f < 7e15 GeV; open curvature
  (v263); black-hole area steps 4 ln 3 - tidal heating suppressed for spins < ~0.9 (v265, v270, v271). Also: neutrinoless double-beta
  decay must exist (m_bb 1.7-3.9 meV, v278); neutrino sum 0.0591 eV.
- v283-v284 (latest): Zhitnitsky's refined QCD dark energy (rho_DE = 3 Hbar H beta(z)/8 pi G) passes (delta chi2 -7.89 vs LambdaCDM,
  1.25 better than w0wa); ADOPTED (fork DE3, user). Lambda replaced by Hbar ~ Lambda_QCD^3/M_pl^2 (natural size); switch z_q, dz_q inputs.
  Prediction 7: dark energy fades into the past - 0.43 of today at z = 2.5, 0.28 at z = 3; w crosses -1 at z 0.59-0.67; kill lines K1-K3.
  v285: the switch epoch is NOT derived - switches tied to -Hdot/H^2 are either frozen and unstable (S1) or runaway (S2); z_q, dz_q stay inputs.
- DE3 thread CLOSED (user, 20:06): switch z_q, dz_q are inputs; last variant reserved. Rerun code/qcdde2.py on DESI DR3 (K2).
- v286 (B2, paper): Gyre's only native CP source is the sense of a twist slip. Electroweak axiogenesis (~5e5 slips) and the Dec 6
  helicity route fail; one EARLY slip at Majorana nu_R washout freeze-out works (M1 ~ 2-5e10 GeV) with four costs. Accommodated, not
  predicted (problems/B2_matter_excess.md).
- v287 (B2 sign): route B keeps electroweak axiogenesis's sign (robust); M1 ~ 5e10-3e11 GeV. With candidate principle P-light (twist
  couples to light only) + same-sense slips: matter iff beta > 0 - CONSISTENT with data. DECIDED (user, 20:32): P-light adopted, early slip accepted; B2 CLOSED (sign predicted: beta > 0).
- v288 (KN1) FAILED: with the physical stiffness (f_pi 92.1 MeV) and e from the Delta-N splitting the knot is too small (r_p 0.688 fm,
  -18%) and too heavy (1.70 GeV); crease-tube string 0.39x lattice; no topological crease strings. Y-junction = interpretation only.
- v289 (Yang-Mills question): Gyre cannot address the Clay mass gap (no own non-abelian theory; Lorentzian; abelian gapless). Knots as
  glueballs: weak ratio match only (G1), spectrum far too sparse (G2, G3 fail).
- v290 (CF1): the strong force in Gyre is borrowed QCD; the 2D ledger lives on horizons, not under particles. The twist medium cannot
  confine by itself (abelian: no N-ality; grain/twist strings 1e21-1e38 x too stiff). Colour-horizon Unruh picture consistent, borrowed.
- v291: a colour-horizon ledger (cells ~1/sigma) is rejected - N = 2/c with c unfixed; no failable prediction.
- v292: emergent SU(3) from three-state grains not viable (6.4x short in bits; Z3 gives N-ality and Y-junctions but stuck at grain scale).
- v293 (user honeycomb image): our bubble as one honeycomb cell is allowed by CMB collision limits (0.002-0.4 expected discs) but not
  predictive (H_F/H_I free); literal tiling = percolation. Image recorded in problems/snowglobe.md as framing.
- v294: the image's six-contact hexagon of collision discs is visible only near the bubble centre (typical observers see 0-1 discs);
  no CMB-anomaly link. Honeycomb image thread complete at paper level.
- v295 (INF1): one borrowed inflation phase meets every demand (3.2 extra e-folds for the curvature hint; reheating >= 5e10 GeV;
  twist f > H_I/2pi) - consistent, no failable prediction (r_min ~2e-22). User's image details recorded in problems/snowglobe.md.
- v296: an axis from a spinning parent black hole is erased by inflation (shear today ~1e-95 vs limit 4.7e-11) - allowed, untestable;
  spin alone cannot set the slip sense (needs infall helicity, random sign).
- v297: Gyre's "resolution" is frozen since BBN - grain spacing (sets G) changed < 1.1% since recombination; grain/smoothing ratio
  (sets alpha) < 5e-8 since z = 1. The image's sharpening belongs to bubble formation/inflation.
- v298: V2's one-field light (light from the baryon field) excluded - pion screening (2.8e26 x the photon-mass limit), r^-6 fields,
  no superposition. "One field" survives only as one substrate of grains.
- v299: random grains give particles tiny momentum kicks (swerves); relic neutrinos must stay cold, so the smoothing length must be
  >= 5e-23 m - window narrowed from 1e-31..1e-19 m to ~5e-23..1e-19 m.
- v300: light and gravity share one RULE (cancel three divergences; gravity s = 1/2..3/2, light s = 2..3) but not one weight: the
  unique degree-6 shared weight flips light's sign (x -10) - a convention (v301).
- v301: that shared weight Q is VIABLE at toy level: massless photon, healthy with a positive coupling, noise x26 (smoothing edge
  1.2e-22 m).
- v302: Q also gives Einstein gravity (Box - R/2, generalized causal-set dAlembertian, Belenchia universality). ONE weight on the grains
  gives light (triangles) and gravity (pairs) at toy level - the user's "3 points" image. Viable, NOT adopted: fork for the user.
- v303 FAIL: tying light's and gravity's couplings needs a smoothing length <= 11.5 l_P, 11.8 orders below the allowed window
  (hierarchy problem in Gyre form). Couplings stay separate; the one-weight rule is shape-only (no alpha-G prediction).
- v304: one coupling survives with two smoothing scales - gravity coarser than light, l_g ~ l_L^2/l_P (2.4e-10 m - 52 um if grains sit
  at the ledger spacing); light window 1.2e-22 - 5.6e-20 m. Hierarchy relocated into tiny kernel fractions; no number predicted.
- v305 FAIL: the ledger read as the horizon's membrane-paradigm conductor gives 1/alpha = 1.2 - 3.5 (needs 106 - 137). Alpha stays an input.
- NEW THREAD EX1 (user, 11 Dec 14:21): does making particles drive the expansion? v309 FAIL: dark energy tracking cumulative star/
  black-hole particle-making gives delta chi2 +54 vs LambdaCDM; growing share <= ~25% at 2 sigma (problems/EX1_expansion_from_particle_making.md).
  v310 PARTIAL: tension built at the particle-making RATE and relaxing (tau 12 Gyr) plus a constant floor fits as well as QCD dark
  energy (-7.61 vs -7.89); predicts 0.65/0.60 of today at z 2.5/3 vs QCD 0.43/0.28. FORK DE4 pending.
- v330 DECISIVE (growth tie-break): with growth data the 4 Dec model (clumping switches the tension on and drains ~10% of dark matter)
  wins - total -11.06 (dAIC -7.06), S8 0.789; QCD, particle-making, overshoot end worse than LambdaCDM. Caveat: its family was picked
  on 3-4 Dec with growth in the fit.
- 13 Dec 13:20: GYRE PAUSED at v349 (user). New line of work: the Sea picture, built from the 2D sea upward - sea/CORE.md
  (core claims S0-S4 + fixed checklist) and sea/LADDER.md (energy ladder, rung by rung). Gyre results are reused as a library.
- v349 FAIL (UF1 fix): the ledger is gauge-blind (universal shift only) - Gyre cannot make the forces meet; no simple set of new
  particles does it at the grain scale within 3% (closest 3.8% at 1e10 GeV, wino/gluino-like triplets + octets). UF1 closed.
- v348 FAIL (user's one-force idea: EM and strong as one force split by the 2D/3D boundary): at Gyre's grain scale the three
  strengths are 33.5 / 48.8 / 52.1 (spread 55%, bar 3%); they cross pairwise at 1e13, 2e14, 3e16 GeV. Needs new particles
  (hypercharge delta b -2.74). Grain-scale unification would be safe from proton decay (~7e46 yr) - if something supplied it.
- v347 FAIL (DIP1-T3): no Gyre scale fixes a condensate dark-matter mass (window 2e-21 - 1e-19 eV; scales miss by 12-47 orders;
  nearest pair mean 1.8e-18 eV, 1.25 orders off). Dark matter stays an input. DIP1 done: dip picture = interpretation, constrained.
- v346 FAIL (DIP1-T2, what a dip displaces): counting knots, particles or entropy breaks universal free fall by 11.8-14.8 orders
  (Ti vs Pt, MICROSCOPE); only total energy works. Dip depth = total energy, as GR says.
- v345 PARTIAL (DIP1-T1, three-dip landscape): bubbles shrink and junction pairs annihilate - no stable closed particle (D1 FAIL);
  two species, not three families (D2 FAIL); walls meet in a stable 120-deg Y (D3 PASS, generic). Particles need a continuous ring
  or sphere of dips, as Gyre's knots already have; the three-state ledger gives walls and Y-junctions, not particles.
- 13 Dec (no new test): user's dip-landscape picture folded in (problems/DIP1_dip_landscape.md, CORE_MODEL interpretive layer):
  particles = settled dips, dips attract by depth, annihilation = dips merging, condensates of shallow dips, flash = harmonic impulse.
  Arithmetic check: a three-dip ledger needs one dip chosen bubble-wide (Z3 walls excluded by ~1e65) - fits snowglobe nucleation.
  Candidate tests DIP1-T1..T3 (Z3 defect pattern, gravity universality via ledger, condensate dark-matter mass).
- v344 CURVED (closed), valid: with an exact solver the sponge's boundary data picks a closed interior, kappa 0.15 (curvature
  radius ~1.3x the horizon), chi2 2.0 vs flat 12.2; drifts only slowly toward flat with N (22.6 -> 12.9 -> 12.2). The sponge does
  not choose flat space; closed conflicts with prediction 5 (open) and measured flatness if the toy boundary = our horizon.
- v343 INVALID (does the sponge choose the interior curvature?): validity check failed (flat two-cap value off 4.9%, bar 2;
  optimiser unstable at some kappa). Raw "closed, kappa 0.3" output does not count; the f 0.30 point is also contaminated by the
  smoothed switch-on. Needs a better minimal-surface solver and an advance rule for near-switch-on points.
- v342 FAIL (W2) resolution check: at R 20 routed sharing is 73% of flat (f 0.40), still rising (44 -> 83% over R 8-20);
  a + b/R extrapolates to 97.5% of flat (not scored). Early sharing zero, switch-on right, at every size.
- v341 FAIL (W2) but the leak is fixed: routing horizon links through interior grains gives exactly zero sharing between
  small opposite caps and a switch-on at f 0.25-0.30 (flat 0.267); sharing above it is 65-71% of flat, rising with size (finite ball).
  Supports "grains = the horizon code's wiring" (flatness of the interior was an input).
- v340 FAIL (sharpening): more qutrits per site cuts the below-switch-on sharing only 20% (bar 50%); flatness above it holds
  (0.33 vs 0.31). The ~1% long-range sharing is intrinsic to the sponge. HC1 summary: a 1/d^2 sponge horizon gives flat-like
  space at large scales (single caps exact, two caps within 6-8%) plus a built-in sprinkle of long-range sharing.
- v339 FAIL (diagnosis): cutting the direct cap-to-cap links removes most of the residual but also the flat agreement (0.31 ->
  0.09 vs 0.29): the long links ARE the interior tube. Smoothed switch-on reads as a one-qutrit-per-site (small bond dimension)
  effect; next test raises qutrits per site and checks the onset sharpens.
- v338 FAIL as pre-registered (two-cap check), near miss: above the switch-on the sponge matches a flat ball within 6% (0.310
  vs 0.292; black hole 0.61) and its amplitude converges to exactly flat (1.16 -> 1.07 -> 1.02); but a small sharing below
  the switch-on (~1% of N) does not fade with N - long links act as shortcuts. Flat space + a sprinkle of shortcuts.
- v337 PASS (HC1 sponge, user's idea): a horizon of qutrits linked like a self-similar sponge (links at every scale, ~1/d^2)
  encodes a FLAT interior in the cap test - curve N f(1-f) within 11%, height 0.28 vs 0.25. Fixed-pore and percolation sponges give
  shells, steeper kernels saddles, dense random a black hole. Toy, caps only: two-cap mutual information is the decisive next check.
- v336 PARTIAL (HC1, bits on the horizon instead of grains; problems/HC1_bits_to_grains.md): scrambled horizon qutrits
  encode a black hole, not space (B1 FAIL); random grain wiring makes the code's area direction-blind (1.12) where a lattice
  does not (1.43) (B2 PASS); bulk info scales ~ area (r^1.79, FAIL as worded vs 1.8). Grains survive as the code's wiring.
- v335 PARTIAL (DE6, dark energy size from the ledger): no frozen ledger length works (misses by 1e9 to 1e95); only today's
  Hubble horizon gives the right order (4x high, no fit) - but that drifts with H, which v313 killed. The size stays an input.
- v334 PARTIAL (A1 knot shedding): splitting a knot costs energy (E ~ Q^0.76; 2->1+1 costs 0.37 E1), so shedding needs
  expansion work - your picture is consistent as an origin. Generations as excited knots FAIL: pair emission caps stable
  excitations at 3x, not 207x / 3477x. Masses stay inputs. Next: DE6 (dark energy size from the ledger), design note written.
- v333 PARTIAL (fingerprint scan): only today's w0 splits the dark-energy-only trio - QCD -0.94, particle rate -0.89, overshoot
  -0.99; at sigma 0.02 rate vs overshoot 4.8 sigma, QCD vs either ~2.4 sigma. Early H(z), redshift drift, ISW: nothing.
- v332 DECISIVE for classes (Euclid decision table): splitting drain / constant / dark-energy-only needs sigma(S8) <= 0.007,
  inside Euclid's reach (0.002-0.004); f sigma8 at z 0.5-0.9 (7-16% below LambdaCDM for every drift) is a second check. The three
  dark-energy-only mechanisms can never be told apart (<= 0.5% everywhere); z 2-3 expansion is too close to LambdaCDM (<= 2.2 sigma).
- v331 INCONCLUSIVE (independent check): KiDS-Legacy + ACT DR6 lensing give the 4 Dec drain +2.60 vs LambdaCDM (leaning against);
  independent lensing sits near LambdaCDM. The drain stays a rival, not the leader; Euclid lensing decides. DE5 -> (c), all rivals equal;
  prediction 9 registered (user, 18:54).
- v329 UNOBSERVABLE (local threshold, voids): extra void expansion today ~5e-5, 2,000x below ordinary gravity's; no signature.
  Dark-energy drift line complete: four mechanisms fit one peak-and-settle shape; growth and z 2-3 data decide.
- v328 PARTIAL (overshoot and settle): dAIC -2.16 with 3 numbers, peak 1.10 at z 0.63 - but the threshold sits at its edge; a ~10 Gyr
  ringing makes the bump, not gravity weakening. Ranks 4th.
- v327 FAIL (gravity-threshold switch-on, "reactor going critical"): best switch z 2.44, dAIC +0.70 - a switch-on alone does not pay;
  the hint needs switch-on plus a slight fade since z ~ 0.5.
- v326 FAIL (frozen relic field, thawing quintessence): delta AIC -0.09; a field that only thaws makes DE larger in the past - the data
  want DE that switches on. Ranking stays QCD, particle-making, 4 Dec model.
- v325 (head-to-head, identical data): delta AIC QCD -3.89, particle-making -3.61, 4 Dec clumping+drain -2.92, constant tension +
  DM drain -0.52 (H2 FAIL): a fixed Lambda trading with dark matter does not give the hint; any confirmed drift needs DE itself to change.
- v324 EXCLUDED (Everpresent Lambda, Model 2 at published amplitude): 0/500 realizations within +9 of LambdaCDM (median +4.4e5);
  flickering dark energy is far too loud for DESI DR2 - supports v313's constant boundary tension.
- v323 PASS (MT1, user 16:39: mass = trapped twist, clock = its cycle, gravity = inflow): equivalence principle is structural in
  Gyre - every field on one causal order, one light cone (problems/MT1_mass_time_gravity.md).
- v322 PASS (prediction 1 vs 2025-26 data): joint ACT x Planck 0.277 +- 0.057 deg, rung 1 at 1.2 sigma, positive at 4.9 sigma;
  ACT on rung 1, Planck leans to rung 2; telling the ladder from an alpha/6 rival needs sigma < 0.023 deg.
- HOUSEKEEPING 11 Dec 16:30 (user): HB1, DM1 CLOSED; P4 (dup of B2), D1 (superseded by HB1), LH1 (decided) closed; R1 solved_in_toy.
  Inputs now include the Higgs value and dark matter.
- v321 (parafermionic horizons): unobservable on every count (entropy shift 1e-79, e^-S suppression); lead closed.
- v320 PASS (HB1, Fermi statistics): possible but not native - three-state cells natively give Z3 parafermions; real fermions need
  one state frozen and 1.5 cells per mode (Bravyi-Kitaev encoding, exact on 1-2 hexagons).
- v319 FAIL (HB1 kill test 4): horizon-ledger counting cannot set the Higgs size (316 tries, none within 5%); any such rule would
  drift >= 300x since BBN. HB1: the ledger stores every field type but does not set their properties.
- v318 (static vs CMB polarization): polarization is ~1,500x weaker than the spectrum at the edge; does not narrow the window;
  prediction 8 unchanged.
- v317 (HB1 3b, fermions): stored cleanly (error 2e-4, trit noise 0.18 (ka)^2.08) - FAIL as worded only (F2 trivially exact);
  handedness lives in the readout kernel, not the trits: chirality stays an input. Fermi statistics untested.
- v316 PASS (HB1 kill test 3a): light read out from the ledger - transverse, both polarisations, no leak, 4 trits per cell,
  dithered noise 0.155 (ka)^1.92. Next: fermions (3b).
- v315 FAIL (DM1, user idea 15:22): Gyre's grain-scale mirror sector is never made after inflation (Omega h^2 <~ 1e-135), so it
  is not the dark matter; dark matter stays an input. Only opening: a neutral mirror state at the smoothing scale (~2-160 TeV).
- v314 PASS (spacetime static, user 15:48): photon energy swerves vs the CMB blackbody raise the smoothing window's lower edge to
  1.18e-21 m (window 1.18e-21 - 1e-19 m); a PIXIE-class spectrometer would see the static for 1.2e-21 - 5.0e-21 m (new target).
- v313 (dark energy as the boundary running through all space): local reading gives w = -1 EXACTLY (a true cosmological constant,
  value an input); the own-cosmic-horizon reading (c^2 = 1/(2 ln 3), no free number) is killed (+47.3). DECIDED (user, 15:53): dark
  energy = uniform boundary tension (Lambda, input), rivals carried for any drift; EX1, EX2 closed.
- NEW THREAD EX2 (user, 11 Dec 14:36): dark energy as the lag of a bunched, nearly incompressible medium. Design note
  problems/EX2_medium_bunching.md: static bunching averages to ZERO (von Laue/virial); only the lag gives pressure, p = (1/6V) d2I/dt2;
  sign is negative only while inflow to clumps speeds up. v311 K1 FAIL: collapse has been slowing for ~10 Gyr, so the pressure is
  positive today for every lag (0.1-20 Gyr). EX2 dead as written.
  v312 FAIL: reversed (medium pushed out) is excluded as all of dark energy (+618); only a ~5-8% ripple on a constant fits (-7.31).
  QCD, particle-making and the ripple all fit the same low-z feature equally: the data do not choose a mechanism.
- NEW THREAD HB1 (user, 11 Dec 00:51): every bulk field read out from the 2D ledger (problems/HB1_fields_from_ledger.md).
  v306 PASS: rebuilt from the whole surface, the honeycomb leaks no direction (anisotropy ~ (ka)^2, scale 1.2e20 GeV). Next: trit amplitudes.
  v307 PARTIAL: one trit per cell gives noise 0.22 (E/5.8e18 GeV); worst case misses the foam bound by 1.35x, realistic passes.
  v308: a dithered trit code makes the noise second order (0.06 (E/5.8e18 GeV)^2; 17 orders under the bound at 30 GeV); FAIL as worded
  only (bar written for linear noise). Kill test 2 ACCEPTED as cleared (user, 01:03; dithered code, a choice). HB1 PAUSED: kill tests 3, 4 open.
- KN1 (knot scale) and CF1 (confinement) CLOSED (user, 11 Dec 00:45): Skyrme knot and QCD borrowed; leads recorded (one-loop knot,
  colour horizon, Z3 Y-junction).
- CORE_MODEL V5 re-audited 11 Dec 2026 (state v305): Lambda/DE3 contradiction fixed, smoothing window, hierarchy wording, inputs list.
- ONE-TRIANGLE-RULE / ALPHA-G THREAD CLOSED (11 Dec 2026, user option 1): the one-weight rule is recorded as SHAPE-ONLY (CORE_MODEL);
  alpha and G are inputs; smoothing window 1.2e-22 - 1e-19 m.
- Summary doc and map updated to v333 (11 Dec 20:15). A1 (knot shedding) design note: problems/A1_knot_shedding.md (T1/T3 done v334). DE6 design note:
  problems/DE6_tension_from_ledger.md. Release notes v283-v331: release_notes_v331.md; Zenodo section draft:
  docs/zenodo_section_2026-12-11.md (user publishes). Open threads: HB1 kill tests 3 (light, fermions) and 4 (Higgs size); release notes v283-v305 (user publishes); tighten kill lines on predictions 1 and 7.
- Release: release_notes_v282.md ready (v245-v282); v224 and v244 notes also unpublished. Only v172 is a published GitHub release.
- Lines below are the history; where they conflict with V5, V5 wins.

## Current model (CORE_MODEL.md, sections V5 then V3)
- Grains = random spacetime events (causal sets, C19, v207); no crystal (C13 demoted).
- Baryons = Skyrme knots of a 4-component field; pions = ripples (C16, v190). Fermions via Finkelstein-Rubinstein (v189).
- Hierarchy = QCD running; input alpha_s ~ 1/49 at grain scale (C17). Leptons = ordinary point particles (v188, v192).
- Gravity = rulers + clocks + flow = GR's 3+1 form / river model (C20, v208). Consistent, not predictive.
- 2D layer supplies counting and horizon physics, not particles (D1, v193). Fork DECIDED (user, 9 Dec 21:08): layer = three-state honeycomb H (L archived as fallback) (v209);
  v218 makes it a data question: H predicts BH area steps alpha = 4 ln 3 = 4.39 (LIGO-Virgo now 15.6 +20.5 -13.3), L predicts none.
  Caveat: mergers may wash out the lines (Coates et al. 2022), so ringdown may not decide it.
  v229: H's qutrit ledger stores entanglement as the qubit toy did (link = ln 3 = one cell; RT and CGLMP pass).
  Kill route for H that survives mergers: tidal heating (vanishes with quantized area); LVK now -13 < H0 < 20, LISA/ET will decide.
- Origin: our bubble may come from a black hole's torsion bounce (C10; v225 consistent: v152's objection obsolete). Matter excess forms after.
  Open hypothesis (v227-v228, not adopted): constants inherited through the bounce; Lambda<->parent mass is only an identity; inheritance implies Smolin selection (strained).
- Light (R1, v231): a twist-only 3D medium carries exactly Maxwell light (two polarizations, one speed); grain dispersion 2.8e7 inside LHAASO.
- Charge (R2, v234): 0.209 deg needs a periodic twist = quantized charge = compact U(1); spin-ice-type route (bulk grains with internal
  states + local ice rule; charges as defects) identified, not built. Next lead toward a functional model.
  v235 PASS: angle links on RANDOM points give light (0.33% at 8000 points) and exactly quantized monopoles. v236 PASS: three-state links obey an ice rule
  on random points (Coulomb phase, free 1/r charges; two states fail). v237 PASS: uniform ring exchange on random grains
  gives massless light with one speed (isotropic to 1.6%). v238 FAILED as designed: causal-set light test
  dominated by the finite sprinkled region (no verdict on relativity). v238b/c failed as graded; v238d PASS: the averaged
  light operator on random events depends only on the Lorentz invariant (5e-7). v239 PARTIAL: one-universe noise demands a smoothing
  length >= 1e-20 m (radio) - below collider bounds but close. Open: ice rule on events (scoped:
  problems/R2_events_scope.md - Gauss law must come from gauge invariance, not a per-event rule).
  v240 FAILED (BD weight diverges); v241b PASS: DERIVED weight P* = 1 - 9/5 xi + 7/10 xi^2 - 1/15 xi^3
  gives exactly Maxwell on random events (E/B = -1 to 1e-10). v242 PASS: works on integer counts on real
  sprinklings; finite regions reach Maxwell as 1/T^2. v243 failed (precision); v243b PASS: waves give a massless
  photon with Maxwell strength plus mild log running (S = -10/pi + w^2(3.21 ln w + B)). v244: triangle-action noise is milder than light's;
  light sets the smoothing scale (~1e-20 m). Charge-and-light thread COMPLETE at toy level (problems/R2_events_scope.md;
  CORE_MODEL section V4; release_notes_v244.md; summary doc section "Latest (v234-v244)"). Also open: U/K (alpha).
- Inputs: alpha (v201), Koide phase 2/9 (v202), twist-wall field's stiffness and mass (v206).

- v245: n = 1 behind 0.209 deg is now the MINIMAL rung of a ladder k x alpha/2 (compact charge + Reece 2023: E integer
  when the slip does not touch gluons). New prediction: precise beta must sit on a multiple of 0.2091 deg.
- v246: the slip as ONE nucleated vacuum bubble containing us (wall = 2D layer, one 2 pi twist; cf. Kaloper DEDE): exactly one
  crossing for every CMB line, isotropic by geometry. Signature: radio onset redshift varies across the sky. Cost: rate ~8 H0^4.
  v256: the slip wall is allowed (tension <= (1.06 MeV)^3) if the twist scale f <= 7e15 GeV.
  v257: telling the bubble from a global slip with radio sources needs ~6e7 sources - impractical. v258: the wall's CMB imprint
  is axial (m = 0), the anomalies are planar - no explanation, no A''/A' test. 0.209 thread complete short of new data.
  v259: smoothing length window 5e-20 - 1e-19 m (tight); no Gyre scale in it; requirement itself needs firming up (coarse-grained noise).
  v260: coarse-grained noise falls as N^-0.47 (near independent); required smoothing drops to ~1e-31 m; v259 tension resolved, window now ~1e-31 - 1e-19 m.
  v261: alpha = 12.5 eps^3 / beta (exact, derived action). Natural beta needs l_k ~ 2 grains, clean light needs >= 1e-31 m: FAIL; alpha stays an input. Next: induced coupling.
  v262: induced coupling (no bare stiffness) needs l_k ~ 1e-57 m with SM matter: FAIL. Alpha thread CLOSED - alpha is an input (v201, v261, v262).
  v263: curvature forecast - +-1e-4 kill lines unreachable at 3 sigma (floor); if the ~0.002 open hint is real, Stage IV gives ~4 sigma, Stage V ~20 sigma.
  v264: Koide phase - with exact Q = 2/3, delta = 0.2222220471 (450 sigma from 2/9); no Gyre loop flux gives it. Phase is an input (thread closed).
  v265: branch H tidal-heating forecast - H suppresses tidal heating by >= 91%; LVK/O5 cannot decide, one 3G high-spin event (~90 sigma) or LISA EMRI decides.
  v266: neutrino sign-flip Koide with JUNO 2026: sum 0.05905 eV, under DESI DR2 0.0592 by 0.15 meV (pass, narrow); not distinct from m1 = 0.
  v267: CosMIn (Dec 6 rule W1) vs branch H - H gives mu 1.27 > 1.042 (inflation 9e21 GeV): incompatible. DECIDED (user): keep H; Lambda an input; thread closed.
  v268: chirality (paper) - no escape without v224 bill: gauge invariance revives doublers, overlap needs Euclidean signature, horizon domain wall is 2+1. R3 closed at present level.
  v269: neutrino sign flip is native - signed circulant eigenvalues give Q = 2/3 identically; neutrinos sit in the one-negative-eigenvalue phase window, charged leptons in the all-positive one.
  v270: spin widens branch H lines - suppression 94% (a=0), 72% (0.8), 30% (0.9), none >0.93. v265 restated: decidable only for spins <~0.9.
  v271: spin census - ~99% of stellar BHs spin < 0.9 (3G tests H routinely); LISA model-dependent (blind if hosts spin ~0.98).
  v272: electron near the window edge is unremarkable (7.7% for a random phase); m_e small needs no fine-tuning in phase terms. Closed.
  v273: quarks with signed circulant roots - all patterns miss 2/3 by >= 0.155; Koide circulant is leptons-only. Quark thread closed.
  v274: quark masses run to the grain scale (one loop) - Q_u 0.894, Q_d 0.736; nearest 0.069 off. Running route closed.
  v275: quarks-horizons-dark energy (user idea) = QCD theta-vacuum DE (Urban-Zhitnitsky): right size (c ~ 0.1) but rho ~ H excluded (delta chi2 +264); refined 2025 model untested.
  v276: electron/proton charge equality - exact (and neutron neutral) IF neutrinos are Majorana; Gyre allows but does not force that. Partial.
  v277: Majorana readings of the neutrino circulant all fail (degenerate pair). DECIDED (user, fork NU1): Majorana adopted - neutrality derived, seesaw, leptogenesis reopened; neutrino structure incomplete.
  v278: Majorana neutrinos keep the three-state rule - heavy-neutrino matrix = M x reflection of the triangle gives light masses lambda^2 exactly (Q = 2/3, sum 0.05905 eV); m_bb 1.7-3.9 meV.
  v279: leptogenesis - exact reflection conserves CP; matter excess needs reflection broken by >= ~0.6% (one new small parameter). Partial.
  v280: quantum corrections break the reflection but not CP - lepton circulant has exact generalized CP (H* = P H P); leptogenesis needs outside CP input.
  v281: symmetric mismatch gives J = 0 (delta_CP 0/180) but cannot produce the large mixing; mixing, CP and leptogenesis likely share one missing ingredient.
  v282: one ingredient for mixing + matter excess fails (chi2 2010; theta13 -35 sigma, theta23 -23 sigma). Lepton mixing, leptonic CP, leptogenesis source = inputs. Thread closed.
  v283: refined QCD dark energy (Zhitnitsky et al. 2606.20036) passes: delta chi2 -7.89 (AIC -3.9), z_q 0.78, phantom crossing z 0.59; switch unexplained.
  DE3 DECIDED (user): adopted. v284: prediction 7 - rho_DE(3)/rho_DE(0) = 0.28 (0.21-0.44); Lyman-alpha DH/rd +1.1% vs LambdaCDM (needs 0.37% errors).
  v285 FAILED: switch epoch not derived (S1 Schwinger factor: no fading, unstable 10^(2.4e8); S2 de Sitter-ness: delta chi2 +0.56, fades too fast). z_q, dz_q inputs.
  v247 FAILED: no vacuum-energy step at the wall in DESI+SN data (opposite sign preferred); any step < few % of Lambda.

- Snowglobe (adopted 10 Dec, problems/snowglobe.md): our universe is a bubble, finite from outside, infinite (open) from inside;
  no wrap-around. v248: predicts open space (Omega_k > 0); own fit 0.0018 +- 0.0012; kill = closed Omega_k < -1e-4 at 3 sigma.
  v249 FORK: the black-hole torsion bounce gives a CLOSED universe - opposite sign; data (lean open) will decide.
  Recorded picture (10 Dec): parent -> black hole -> child region (separate in the 2D sea) -> our open bubble; the 2D boundary is
  distributed - every observer's horizon is the glass, every black hole a drain (problems/snowglobe.md).
  v250: CMB bubble-collision bound allows it. v251 EXCLUDED: horizon (holographic) dark energy is worse than Lambda by +44.
  v252: black holes cannot be draining MASS (GW250114 area law; X-ray binary orbits shrink: drain < 1.6e-8 /yr); the drain is information-only.
  v253: black holes AS dark energy (coupled, mass ~ a^k): k = 3 beats Lambda by 2.4 (no extra parameter); best k 2.85 (-5.9). Inconclusive.
  v254 FAILED: stellar black holes reject k = 3 (LVK ~3.7 sigma; Gaia BH1/2; NGC 3201) - black holes as THE dark-energy source disfavoured.
  Interpretation recorded (problems/dark_energy_meaning.md): expansion balances 2D ledger and 3D bulk; Lambda = ledger capacity.
  v255: no testable deviation - ledger microstructure shifts H^2 by ~1e-122; interpretation stays non-predictive.

## Predictions on record (full 0.209 deg sheet: problems/predictions_0209.md, v233)
- Light rotation, reading A (v230: better as A', a global 2 pi slip of the twist at z_step; 'one' not derived; sign v232: rests on one assumption, same-sense release): one late twist wall, beta = alpha/2 = 0.209 deg for the CMB AND reionization-era light (v197-v198, v203).
- Light rotation, reading C: matter pushes the twist; reionization/CMB ratio R = 0.30 (v210-v214; EP, CP, handedness, DE-noise checks pass).
  v219: LiteBIRD (sigma ~0.05 deg on reion - rec) separates A from C at ~3-4 sigma. Newest ACT fit 0.204 +- 0.058 deg (A: 0.209).
  v221: neither reading predicts sky-varying rotation (C: A_CB ~ 4e-12); a detected anisotropy would kill both.
  v222: radio jets (0.4 +- 0.9 deg) consistent; ~4-6e5 sources beyond z ~ 1.5 test A's wall step (complements LiteBIRD).
- Dark energy = square-root noise of grains processed: 4.0e-122 vs 2.9e-122 Planck units (Sorkin; v213); fixed bit budget framing (v215).
  v216 FAILED the literal rule: the same noise is ~3x the total density in the early universe (rms 2.73 alpha); quiet early needs
  alpha <= 0.05, leaving today's DE ~10x short. Bridge no rescue. Variants left (budget 3): ZAS model, horizon-links noise, positive-only.
  v217 FAILED: horizon-link noise off by 1e60; full link count = holographic DE: quiet early but wa = +0.44 vs DESI wa < 0.
  Variants used 3/3. Line CLOSED: Lambda is an input. v220 spent the last variant (ZAS everpresent Lambda: delta chi2 +849 vs LCDM). Data: code/fetch_data.sh.
- Weak lead: three-state grains + half-swap gate give Koide Q = 2/3 for charged leptons (v199); fails for quarks and neutrinos
  (v226: no quark triplet passes with a look-elsewhere control; quark masses stay inputs).
  C22: the same three states give the 4 ln 3 area step (v218) in branch H; exact S = A/4 then needs grain spacing 2.096 l_P.

## Open
H's lattice kept out of the bulk: discharged under F3 (v223); chirality (R3): route found, not derived (v224: needs a right-handed neutrino per generation + grain-scale mirror sector); carrier of reading A's twist; particles directly from the layer; derive the Koide phase; A1, K1, P4 (older).
Pending user action: publish a GitHub release (session cannot create releases); notes ready in release_notes_v224.md (tag v224).

## Key files
problems/REVIEW_2026-12-09.md, problems/GAPS_2026-12-09.md, problems/birefringence.md, problems/generations.md,
problems/translation_links.md, connections/registry.yaml (C01-C20), problems/open_problems.yaml.
