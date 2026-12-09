# B1 brainstorm: an independent check of the balloon-skin boundary (paper, 2026-12-08 23:50)

Skin picture (v172, PRINCIPLES.md 3): strands in the boundary are stretched equally in both surface directions; knot
energy in the skin E = a E_1D(a); the skin tears at a = 3/2. Gave the matter amount 2.2x too little (7th variant: weak).

## Constraints
Any consequence must be checked against something other than the matter amount it was built for, or must be decisive.

## Candidates (with kill-test estimates)
1. **Release splash when a knot leaves the stretched skin for the bulk.** A knot in skin stretched 1.5 holds
   1.5 x 71.31 = 106.97 units vs 71.92 in the bulk: up to 48.7% of its rest energy can be shed as a splash.
   That splash thermalises (O2), adding entropy AFTER the matter bias is set (the bias is set during the crossing), so it
   dilutes v172's matter ratio: by up to 14-20x (2.47-4.1 knots per photon) -> 31-45x too little.
   The skin picture survives (S1, factor 10) only if at most 6-10% of the excess is radiated; the rest must stay in the
   skin or return to it. Decisive and cheap: one release simulation (like v166) with the skin scaling.
2. **Sign of the birefringence angle.** In-plane stretching is symmetric, so twist can only be released along the
   outward normal; earlier work found "release outward -> beta > 0". Measured beta is positive. Consistent, but not blind
   (sign already known). Low value.
3. **Bit density on the stretched skin.** Stretch 1.5 lowers the boundary bit density by 2.25; with the earlier one-ball
   information budget this moves mu from ~0.765 to ~0.34, at the edge of the allowed window [0.337, 1.042]. Speculative
   mapping (does the skin stretch apply to the budget?). Medium value.

## Ranking (payoff, odds, cost)
1: (3, 2, 3) -> first. 3: (2, 1, 2). 2: (1, 3, 3) but not blind.

## Proposed registered test (v175, variant 1 of 3 for B1)
Release a relaxed knot from biaxial skin stretch a = 1.5 (skin scaling, as v172) into unstretched bulk on the chain
(v166 method). Measure the fraction of the excess energy (35.05 units) radiated away from the knot after settling.
Prediction set from the constraint, not from a guess at the dynamics: PASS if the radiated fraction of rest energy is
<= 6% (skin picture survives at 4.1 knots/photon); FAIL if > 10%; between 6 and 10%: depends on knots per photon.
Pre-mortem: a FAIL kills the skin picture for the matter amount (the splash dilutes it 30-45x); a PASS adds an
independent dynamical check to the skin picture.

## v175 result (2026-12-08 23:59): PARTIAL, leaning FAIL
Splash 8.23% of rest energy. Under the chain's own 4.1 knots/photon: matter 12.5x too little (fails factor 10); under 2.47: 9.0x.
### Pause and analyse (v175)
- **Diagnosis:** the skin picture is internally consistent (release behaves as predicted: Derrick scaling, no unwinding),
  but its matter amount does not survive the entropy its own knots release. Possibly a missing ingredient (where the
  splash goes) or the wrong order (bias set after release?).
- **Possible fixes:**
  1. *Splash stays in the boundary:* if the knot's excess radiates back into the skin/2D layer (translation on horizons,
     PRINCIPLES.md 2) instead of into the bulk plasma, no dilution. Kill test: in the chain, does a splash launched at the
     skin edge travel inward or outward? (direction of release; ties to the outward-release birefringence sign).
  2. *Bias set after release:* if the twist bias is fixed only when the knot settles in the bulk, the splash entropy comes
     first and does not dilute. Kill test: timing of bias-setting in the v151/v158 chain.
  3. *Fewer knots per photon (2.47, v115 setting chain):* survives marginally (9.0x). Tuning-like; v115 and the KZ count
     come from different arguments.
  4. *Accept:* the skin picture fails for the matter amount; problem 4 stays open (budget for B1: 2 variants left).
- **Question for the user:** which fix to examine (1 and 2 are paper checks), or accept the failure?
- **Decision:** pending.

## User (2026-12-09 00:02): no splash; a molten, expanding gumball whose strings break off into balls
- This is Rayleigh-Plateau pinch-off: a stretched liquid thread breaks into drops whose spacing is set by the thread's
  thickness (fastest-growing wavelength = 9.015 radii = 4.507 diameters, inviscid).
- Effect on v175: v175 assumed a knot formed compressed in the skin and then released suddenly (Derrick mismatch -> 8.2%
  splash). In the pinch-off picture knots are born from the thread at the size the instability selects, so the
  compressed-then-released mismatch need not arise. BUT pinch-off itself releases energy: drops have 20.7% less surface
  than the thread segment they came from (drop radius 1.89 thread radii). Where that goes (drop motion/oscillation ->
  heat in the bulk, or retraction of the remaining strand into the boundary) decides the dilution. Needs simulation.
- **Unscored coincidence (found post hoc, look-elsewhere applies):** pinch-off spacing / thread diameter = 4.507 for a
  one-grain-thick strand vs the soup knot width sqrt(K/U) = 4.523 grains (0.36%). K/U = 20.46 was set from the hypercharge
  coupling (alpha_Y^-1 = 56.85 = 4 pi sqrt(K/U)), and the log notes "needs a microscopic rule for K/U" (two entropy-based
  rules failed in v88). The pinch-off rule would give alpha_Y^-1 = 4 pi x 4.507 = 56.64. Caveats: definitional mapping
  (knot length vs drop spacing), inviscid fluid-thread physics assumed for a strand of twist, target depends on the
  sea-scale running assumption. Must be tested blind before it counts (e.g. predict the other two couplings, 48.3 and
  51.1, from multi-strand versions written down in advance).
- v175 fix list gains fix 5: pinch-off picture (knots born at natural size; strand retracts into the boundary).

## v176 result (2026-12-09 00:20): PARTIAL
Registered fast pinch-off (0.32): bulk 7.41%, boundary 0.55% (skin reflects radiation into the bulk). Post-hoc: slow
pinch-off (> ~1.3 knot crossing times) keeps the bulk share under 6%; adiabatic limit -> ~0.
### Pause and analyse (v176)
- **Diagnosis:** the outcome hinges on one unknown, the pinch-off speed. The boundary does not absorb the splash
  (gap mismatch reflects it), so fix 1 in its simple form fails; slow separation (energy returned as work) works.
- **Possible fixes / next:**
  1. Derive the pinch-off time from the soup instead of the inviscid-fluid estimate: e.g. strand thinning set by the
     bubble's expansion rate (the gumball expanding) vs the knot's crossing time. If expansion-driven, the relevant time is
     the Hubble time at knot setting (v115: ~56 Planck times vs knot crossing ~1 grain/c ~2 Planck times): very slow ->
     adiabatic -> no splash. Kill test on paper; then variant 3 of 3 registered with the derived time.
  2. Accept PARTIAL: skin matter result survives only for slow pinch-off.
- **Decision:** pending the user.

## v177 (2026-12-09 00:27): PASS (weak). B1 CLOSED.
User rule: pinch-off at the expansion rate -> T_p = 2.51 crossing times -> bulk 2.74%. Skin picture survives its splash;
matter becomes ~6.3x too little (4.1 knots/photon). Budget spent; no more B1 variants.

## After closure, user question (00:24): do strands vibrate vigorously with the medium as they separate? (paper, unscored)
- Thermal shaking at knot setting: typical period ~2 pi/T ~ 50 Planck times (T/H ~ 7), slower than the pinch-off
  (22.7 t_P); each mode carries ~T = 1.4% of a knot's energy. So the shaking is gentle and mostly rides along; it does not
  snap strands early (which would raise the splash, v176 curve).
- Equilibrium vibration exchanges energy both ways with the plasma: no net extra entropy. Random shaking does choose WHERE
  strands break, which is the Kibble-Zurek knot count (4.1 per photon) already in the model.
- Vigorous, non-thermal shaking would need parametric resonance with the expansion (as in cosmological preheating):
  requires a strand mode near the expansion rate H, but the knot's own frequency (73 T, period ~2.7 t_P) is ~130x H. No resonance.
- Result: vibrations do not change v177 materially. Possible future refinement: small corrections from the thermal
  spread of pinch-off times (some strands separate faster than average).

## Blind test of the pinch-off coincidence (2026-12-09 00:35)
Registered code/pinchrule_predeclared.md (hash in the list). Naive closed-form bundle rules for the weak and strong forces
fail post hoc (40.0/32.7 and 56.6/56.6 vs 48.3/51.1). The blind test is a 3D simulation of the soup's own strand
breaking up: spacing/thickness must be 4.51 +/- 5%. To build next.
### Pause and analyse (naive bundle rules)
- Diagnosis: wrong mechanism, or a missing rule for how multi-strand (SU(2), SU(3)) knots share twist.
- Fixes: (1) run the registered simulation first: if a soup strand does not break at the RP spacing, the whole idea goes;
  (2) only then look for the multi-strand rule, from the bit-pattern picture (v-compat: colour as 2-bit patterns).
- Decision: (1) first.
