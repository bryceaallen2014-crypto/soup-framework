# What dark energy is in Gyre: an interpretation (recorded 10 Dec 2026; not a test, no new prediction yet)

## Statement
Expansion is space emerging to balance the 2D ledger (horizon degrees of freedom) against the 3D bulk; dark energy is the approach to
that balance; Lambda is the CAPACITY of our patch of the 2D sea - the number of ledger cells our bubble's horizon holds at equilibrium
(about 1e122).

## Basis
- Padmanabhan 2012 (arXiv:1206.4916), "emergence of cosmic space": dV/dt = L_P^2 (N_sur - N_bulk). A de Sitter universe satisfies
  holographic equipartition N_sur = N_bulk; the mismatch drives accelerated expansion. Substituting rho = -p recovers the standard
  Friedmann equation (flat case), so it agrees with every fit in this project by construction.
- Matches the framework's earliest idea (expansion as information processing; areas/information-universe idea, 4 Dec).
- Explains why black-hole versions failed (v253, v254): the cosmic horizon holds ~2.6e122 k against ~3e104 k for all black holes
  (Egan & Lineweaver 2010) - the 3D -> 2D process that sets dark energy is at the cosmic horizon (each observer's "glass"), not at the
  black-hole pores.
- Three-layer picture: the capacity could be inherited from the parent black hole; v227 found ~1e122 cells corresponds to a parent of
  ~1e22 solar masses - an identity, not a prediction.

## Honest status
An interpretation consistent with all data, not a derivation. It does not explain the value 1e122, and in a flat universe it predicts
nothing beyond standard cosmology. Gyre-specific deviations to look for: three-state ledger counting, open curvature (snowglobe),
information-only drain - any of these changing the balance law would give a testable dark-energy evolution.

## Closed routes (for the record)
Grain noise (v213, v216), horizon links (v217), everpresent Lambda (v220), vacuum step at a wall (v247), holographic dark energy tied
to the future horizon (v251), black holes as the source (v253 inconclusive, v254 failed). Lambda remains an input.


## v255 (pre-registered, code/balance_predeclared.md): can the ledger change the balance law detectably? - NO
- Three-state cells: a constant factor in the surface count, absorbed into G (measured locally): no change.
- Ledger discreteness (log corrections to the area law): changes H^2 by ~(H0 l_P/c)^2 = 1e-122 - undetectable.
- Open curvature: the balance law works in curved space with the areal volume and gives the standard equation with curvature - nothing new.
- Information-only drain: would add a term, but no Gyre rule fixes its size.
Conclusion: Planck-scale ledger structure cannot show up in today's expansion (suppressed by 1e-122). "Lambda = ledger capacity" stays an
interpretation; only a macroscopic rule (for example, for how fast information drains into children) could turn it into a test.


## v267 (pre-registered, code/cosminH_predeclared.md, SHA on file): CosMIn vs branch H - FAIL (tension between adopted pieces)
(code/cosminH.py, cosminH.json; earlier work: code/gravity/cosmin.py, left.py, bits - Dec 6, before branch H)
- The one existing route from the ledger to Lambda's VALUE is CosMIn (Padmanabhan & Padmanabhan): Lambda follows from the inflation
  scale if the cosmic information budget is fixed. Gyre's Dec 6 rule W1 sets the budget to one ledger cell's surface (mu = r^2 / l_P^2,
  mu = 1 = Padmanabhan's 4 pi). Allowed: 0.337 <= mu <= 1.042.
- Branch H (decided Dec 9) stores one trit per 4 ln 3 Planck areas on a honeycomb: mu = 1.269. That needs an inflation scale of
  9e21 GeV - 660,000 x above the B-mode limit, and above the Planck scale. Square or random packing of trits also fails (mu 1.10, 1.21).
- This was never re-checked when H was adopted (C22). It is the same exclusion Dec 6's X1 found for random trits.

Pause and analyse.
- Diagnosis: three-state cells carry more information per cell than the CosMIn budget allows; with a fixed ledger density (A/4) the
  cells are larger, the budget bigger, and the required inflation scale rises exponentially (V^1/4 ~ exp(6 pi^2 mu)).
- Possible fixes: (1) keep H; CosMIn is not Lambda's mechanism; Lambda stays an input (no change elsewhere). (2) keep CosMIn; revisit
  the LH1 fork toward bits / branch L (random/bit: mu 0.765, inflation ~1e9 GeV - but then X2 (plateau n_s fails) and X3 (thermal
  leptogenesis fails) come back). (3) a different budget rule - a new variant that must be justified before being tried.
- Questions for the user: LH1 was your decision. Which do you prefer - (1), (2), or have me look for a justified (3)?
- Decision pending the user. Until then: Lambda stays an input; branch H stands; the tension is recorded in CORE_MODEL V5.
- DECIDED (user, 10 Dec 2026 17:28, option 1): keep branch H. CosMIn is not Lambda's mechanism in Gyre; Lambda is an input. The
  ledger-capacity reading (~1e122 cells) stays an interpretation only. Lambda thread CLOSED (DE1, v251, v253-v255, v267).


## v275 (pre-registered, code/qcdde_predeclared.md, SHA on file): quarks and dark energy via the horizons - FAIL (shape excluded)
User's idea (10 Dec): quarks were throats/gaps in the 2D bit matrix whose fractional charges come from the vacuum angle theta = 2 pi/3;
the 2D boundary is now every horizon; horizons may set dark energy - so quarks may be tied to dark energy.
Published version of the same chain: Urban & Zhitnitsky - QCD's theta-vacuum (the Veneziano ghost) in a universe of size 1/H carries
vacuum energy rho_DE ~ H Lambda_QCD^3. (code/qcdde.py, qcdde.json)
- Z1 size: right order of magnitude - the coefficient needed is ~0.1 (0.093 at the fit's h, 0.104 at h = 0.68); borderline.
- Z2 shape: dark energy proportional to H (no extra parameter) against DESI DR2 + Planck + Pantheon+: delta chi2 = +264 vs LambdaCDM -
  EXCLUDED. It puts twice today's dark energy at z = 1 (w0 = -0.74, w(1) = -0.59); supernovae, BAO and the CMB all object.
- Z3 variant alpha H + beta H^2: the fit sets beta to zero; same +264, EXCLUDED.
Pause and analyse.
- Diagnosis: the QCD-horizon coincidence gets the SIZE of dark energy right from quark/gluon physics, but dark energy proportional to
  the horizon rate H grows too fast into the past. Data want something close to constant (or DESI's mild evolution).
- Possible fixes: Zhitnitsky's refined 2025/26 model (DESI-motivated, w crossing -1, rho approaching a constant set by Lambda_QCD) -
  not tested here; it would be a new pre-registered test of that published model, with Gyre borrowing it.
- Questions for you: do you want the refined model tested (it is the live version of your idea in the literature)?
- Decision: the simple quark-horizon-dark-energy link is excluded by data; the idea's order-of-magnitude success is recorded.

## v283 (pre-registered, code/qcdde2_predeclared.md, SHA on file before computing): refined QCD dark energy - PASS (borrowed model)
Model tested: Lee, van de Bruck, Di Valentino, Van Waerbeke & Zhitnitsky, arXiv 2606.20036 (built on Van Waerbeke & Zhitnitsky,
arXiv 2506.14182). rho_DE = 3 Hbar H beta(z)/(8 pi G): v275's "dark energy proportional to H" times a logistic switch beta(z) that
turns the QCD topological contribution on at late times (beta(-1) = 1; free: z_q, dz_q). Same data and pipeline as v275.
(code/qcdde2.py, qcdde2.json)
- Q1 fit PASS: delta chi2 = -7.89 vs LambdaCDM (delta AIC -3.9), every data set improves (BAO -3.5, CMB -1.7, SN -2.7); 1.25 better
  than w0wa with the same parameter count. Paper reproduced: z_q 0.78 (1-sigma 0.5-0.9; paper 0.68 +0.31 -0.14), dz_q 0.73
  (0.82), Hbar 57.6 km/s/Mpc (58.8). w0 = -0.94, phantom crossing at z = 0.59, w(1) = -1.15. A switch later than z ~ 1.1 is excluded.
- Q2 control PASS: the same switch on a constant is worse by 4.84 - the H factor (the QCD signature) is doing real work.
- Q3 size PASS: cbar_H = 0.44 at Lambda_QCD = 100 MeV. Cube-sensitive: 0.055 at 200 MeV. An order-of-magnitude match, as in v275.
- Q4: the switch is two fitted numbers; nothing in QCD (or Gyre) says why the topological term turns on ~6 Gyr ago.
- Q5: Gyre borrows the model. The late twist wall's z_step is free (v230, v247), so z_q ~ 0.7 earns no credit.
Meaning: the user's quark-horizon-dark-energy idea (v275) has a live, data-favoured version - with v275's shape failure repaired by
a switch that is put in by hand. It ties Lambda's SIZE to QCD (order of magnitude) and its late evolution to H; it does not derive
the switch. Lambda stays an input in Gyre unless the user adopts this reading (fork DE3, below).
Distinctive output (forward test, not yet pre-registered as a forecast): dark energy fades into the past - at z = 3 it is 0.28 of
today's (LambdaCDM 1, the CPL fit 0.68). DESI Lyman-alpha BAO (z ~ 2.3) and DR3 / Euclid can test this.
To finish this thread: the user decides fork DE3 - (a) adopt QCD-DE as Gyre's dark-energy reading (borrowed; switch an input; Lambda
replaced by Hbar ~ Lambda_QCD^3 / M_pl^2) or (b) keep Lambda an input and record QCD-DE as a compatible literature model. Under (a)
the moratorium requires a failable prediction: the z ~ 2-3 fading forecast is the candidate.

## Fork DE3 DECIDED (user, 10 Dec 2026 19:47, option 1): adopt QCD dark energy as Gyre's dark-energy reading
Borrowed (Lee, van de Bruck, Di Valentino, Van Waerbeke & Zhitnitsky 2026), not derived. Inputs: Hbar (replaces Lambda; natural size
Lambda_QCD^3/M_pl^2, v283 Q3), z_q, dz_q. Switch form (logistic) frozen; DE3 variant budget 3, none used. The ledger-capacity reading
(Lambda ~ 1e122 cells) is retired as the mechanism; DE is QCD's topological vacuum term in an expanding universe of rate H.

## v284 (pre-registered, code/qcdfade_predeclared.md, SHA on file before computing): prediction 7 - forecast filed
(code/qcdfade.py, qcdfade.json; band = parameter sets within delta chi2 <= 1 of the v283 best fit, profile in z_q)
- F1: rho_DE(z)/rho_DE(0) = 1.02 (z 1), 0.86 (1.5), 0.64 (2), 0.43 (2.5; band 0.36-0.59), 0.28 (3; band 0.21-0.44). LambdaCDM 1;
  CPL fit 0.74 (2.5), 0.67 (3). w0 = -0.94 (-0.97 to -0.92); w crosses -1 at z = 0.59-0.67 (CPL fit 0.38). DE peaks near z ~ 0.6-1.
- F2 (record, already fitted): DR2 Lyman-alpha pulls - QCD-DE +0.64 (DH), -0.19 (DM); LambdaCDM -0.31, -0.19.
- F3 expectation MISSED (favourable side): DH/rd at z = 2.33 differs from LambdaCDM by 1.12% (expected < 1%; 0.95 DR2 sigma);
  DM/rd identical (0.000%). A 3-sigma split needs 0.37% errors (expected < 0.35%).
Pause and analyse.
- Diagnosis: the expectation guessed both distances would move by under 1%. DM barely moves because the CMB fit pins the integrated
  distance (the fit trades h and Omega_m to keep it); DH is local, H(2.33) is lower when dark energy has faded, so all the signal sits
  in DH. The miss is in our favour: Lyman-alpha is a slightly sharper test than expected. No kill line changes.
- Possible fixes: none needed; the expectation was an estimate, the forecast numbers stand as computed.
- Questions for you: none blocking. The decisive routes remain K1 (DE reconstruction at z ~ 2-3) and K2 (refit on DESI DR3).
- Decision: forecast filed as Gyre prediction 7 (problems/predictions_0209.md). Lyman-alpha alone needs ~3x DR2 precision.
Kill lines: K1 rho_DE(2.5)/rho_DE(0) > 0.59 at > 3 sigma; K2 rerun of qcdde2.py on newer data with delta chi2 >= +9 vs LambdaCDM
(>= 0 returns Lambda to an input); K3 w > -1 for all z < 1.5, or w0 < -1, at > 3 sigma.

## v285 (pre-registered, code/qcdswitch_predeclared.md, SHA on file before computing): why the switch at z ~ 0.7? - FAILED
(code/qcdswitch.py, qcdswitch.json)
Paper stage: neither QCD paper fixes z_q. arXiv 2606.20036 calls beta an uncomputed suppression factor; arXiv 2506.14182 ties it to the
adiabatic condition |Hdot|/H << Hbar and gives one explicit factor, from the 2D Schwinger model, 1/(1 + |Hdot|/(H Hbar)).
Two switches built from that physics (budget: DE3 variants 2 of 3 used):
- S1 (Schwinger factor, beta = 1/(1 + eps H/Hbar)): delta chi2 -2.55 vs LambdaCDM (delta AIC -0.55): INCONCLUSIVE. Dark energy does
  not fade (rho(3)/rho(0) = 1.04 - would break prediction 7's K1). Worse: the self-consistent dynamics is violently unstable forward
  in time - a perturbation grows by 10^(2.4e8) between z = 1100 and today, so S1 needs absurd fine tuning. Not viable.
- S2 (de Sitter-ness, beta = max(0, 1 - 2 eps/3)): delta chi2 +0.56 (delta AIC +2.56): INCONCLUSIVE, no better than LambdaCDM. Dark
  energy is exactly zero until z = 4.1, then switches on explosively; fades much too fast (rho(3)/rho(0) = 0.06); 8.4 worse than the logistic.
- Deviation from the pre-registration (recorded in the code header): the planned fixed-point solver was numerically unstable; the exact
  ODE in rho_DE showed Hbar is not fixed by flatness, so each switch has ONE free parameter, not zero. Grading bars unchanged.
- Context only (not counted): acceleration starts at z_acc = 0.66 (LambdaCDM) / 0.70 (logistic fit), inside the z_q band 0.45-0.93.
Pause and analyse.
- Diagnosis: the data want a switch between the two - dark energy about a quarter of today's at z = 3 (logistic), not ~1 (S1) and not
  ~0 (S2). Tying beta to eps = -Hdot/H^2 self-consistently makes the dynamics either frozen (S1) or runaway (S2): rho feeds back on
  Hdot, which feeds back on beta. A switch tied to the background (not to itself) avoids this, but the QCD papers give no such clock.
- Possible fixes: the last DE3 variant - e.g. beta a function of the matter fraction Omega_m(z) (external clock, no feedback) or of
  eps computed from matter alone. Each adds a shape choice; with z_acc ~ z_q this risks a post-hoc fit.
- Questions for you: spend the last DE3 variant, or accept z_q, dz_q as inputs (recommended)?
- Decision (pending the user): the switch epoch is not derived; z_q, dz_q remain inputs; prediction 7 stands unchanged.

## DECIDED (user, 10 Dec 2026 20:06, option 1): z_q, dz_q accepted as inputs; last DE3 variant NOT spent. DE3 thread CLOSED.
Final state of the dark-energy line: dark energy = QCD's topological vacuum term in an expanding universe (borrowed, Zhitnitsky et al.;
fork DE3). Explained: its size to an order of magnitude (Hbar ~ Lambda_QCD^3/M_pl^2, v283 Q3) and that it scales with H (v283 Q2).
Inputs: Hbar (cube-sensitive coefficient), switch epoch z_q and width dz_q (v285: not derivable from the adiabatic condition).
Live test: prediction 7 (fading dark energy, v284) with kill lines K1-K3; rerun code/qcdde2.py unchanged on DESI DR3 for K2.
DE3 variant budget: 2 of 3 used; the last is reserved for a new reason (e.g. a QCD computation of the suppression), not for fitting.

## v313 (pre-registered, code/everyw_predeclared.md, SHA on file; code/everyw.py, everyw.json): boundary everywhere -> w = -1? - PARTIAL
Reading under test (user, 11 Dec 15:29-15:33): dark energy = the uniform tension of the 2D-3D boundary running through all of space.
- R-A (local horizons through every point, Jacobson-style): w = -1 EXACTLY by symmetry (the tension is the same in every frame);
  drift only from Planck-scale ledger detail, <~ (H l_P)^2 ~ 1e-122 (v255). Never thins out - a true cosmological constant.
- R-B (each point's own cosmic horizon, trit equipartition): c^2 = 1/(2 ln 3) fixed, no free number. KILLED: delta chi2 +47.3 vs
  LambdaCDM (BAO +18, CMB +14); w = -1.16 today, -0.81 at z 1 - it thins and drifts the wrong way (as v251).
Reading: "the boundary is everywhere" gives dark energy that never thins out only in the LOCAL reading, and then it is exactly a
cosmological constant (value an input). It cannot produce DESI's drift; if the drift is confirmed, one of the rivals (QCD v283,
particle-making v310, the 4 Dec dark-matter drain) must carry it on top.

## v324 (pre-registered, code/everpresent_predeclared.md, SHA on file; code/everpresent.py, everpresent.json): Everpresent Lambda - EXCLUDED (Model 2, published alpha, mu)
Dark energy fluctuating with the randomness of the spacetime events (Sorkin; Zwane-Afshordi-Sorkin Model 2, alpha 0.8824, mu 0.9804),
500 realizations conditioned on today's value, vs DESI DR2 + Planck (compressed) + Pantheon+. Sanity: LambdaCDM written as a
realization gives delta chi2 -0.01 (code correct).
- E1 FAIL: median delta chi2 +4.4e5; even the best 1% are worse than LambdaCDM by > +2,900.
- E3 EXCLUDED: 0 of 500 within +9 (bar for "viable" 5%, "excluded" < 0.1%).
- E2 (reported): the best realization, refitted, is still +274. Typical realizations put dark energy at tens of percent of the total -
  positive or negative - at z ~ 2-1100, which the CMB distance and DESI's ruler reject.
Reading: at the published fluctuation size, a randomly flickering dark energy is far too loud for today's data (DESI DR2 is much
tighter than the BAO used in 2017). Only a much smaller amplitude - well below the natural causal-set size - could survive, and then it
is close to a constant. This supports v313's choice: the boundary tension is constant; the grains' static shows up in the CMB spectrum
(prediction 8), not as a flickering Lambda. Consistent with Gyre's own grain-noise versions (v216-v220: too loud early).

## v325 (pre-registered, code/h2h_predeclared.md, SHA on file; code/h2h.py, h2h.json): head-to-head of drift explanations - H2 FAIL
Identical data (DESI DR2 + compressed Planck + Pantheon+), delta AIC = delta chi2 + 2 x extra numbers:
| model | delta chi2 | extra | delta AIC |
| B QCD dark energy (v283) | -7.89 | 2 | -3.89 |
| C particle-making rate (v310) | -7.61 | 2 | -3.61 |
| D 4 Dec clumping switch-on + dark-matter drain (refitted) | -6.92 | 2 | -2.92 (dark matter -10.5%) |
| E constant tension + dark-matter drain (w = -1, Q = xi H rho_c) | -2.52 | 1 | -0.52 |
- H2 FAIL: a CONSTANT tension trading energy with dark matter does not explain the hint as well as the rivals (3.4 AIC behind QCD).
  Its best flow is tiny and runs tension -> dark matter (xi = -0.0066); dark energy stays positive (1.05 x today's at z 3).
- B, C, D are within ~1 AIC of each other: the data reward a dark energy that is weaker in the past (or switches on), not merely a
  dark-matter exchange with a fixed Lambda. Growth (S8) tie-break deferred (D drains 10% of dark matter; the others do not).
Reading: if DESI's hint is real, it needs dark energy itself to change (or switch on), which conflicts with v313's exactly-constant
tension; the simplest reconciliation (constant tension + drain) fails. Prediction 7 stands as worded: constant, with a rival needed
for any confirmed drift.

## v326 (pre-registered, code/frozen_predeclared.md, SHA on file; code/frozen.py, frozen.json): frozen relic field - R1 FAIL
User's "vents and fish" (17:26): dark energy as the symptom of a relic field frozen in an in-between state since the flash, mass
~1e-33 eV, now thawing. Scherrer-Sen thawing quintessence, one extra number (w0 >= -1, no phantom).
- R1 FAIL: best w0 = -0.945, delta chi2 -2.09, delta AIC -0.09 vs LambdaCDM (needed <= -2). Profile: w0 -0.95 -2.08, -0.90 -0.68,
  -0.85 +4.1, -0.80 +12.3: only a barely thawing field is allowed (w0 >~ -0.9).
- R2: ranks with the constant tension + drain at the bottom (QCD -3.89, particle-making -3.61, 4 Dec model -2.92, drain -0.52,
  frozen -0.09).
- Why: a thawing field makes dark energy slightly LARGER in the past (1.08 x today's at z 3) and weakening only recently. The data reward
  the opposite at high z - dark energy weaker before z ~ 1-2 (switch-on or bump) - which a frozen field that only thaws cannot do.
Reading: a frozen relic that merely thaws is allowed (it is nearly Lambda) but does not explain DESI's hint. If the hint is real, the
mechanism has to make dark energy SWITCH ON or grow from below, as QCD, particle-making and the 4 Dec model do.

## v327 (pre-registered, code/gravthresh_predeclared.md, SHA on file; code/gravthresh.py, gravthresh.json): gravity-threshold switch-on - T1 FAIL
User's "reactor going critical" (17:59): translation turns on as mean matter density drops below a threshold.
- T1 FAIL: best switch at z_th = 2.44 (threshold density 12.5 x today's critical), sharpness n = 2.3: delta chi2 -3.30, delta AIC +0.70
  (two numbers do not pay for themselves). Dark energy 0.26 x today's at z 3, 0.72 at z 2, ~1 by z 1; w = -1.00 today.
- Why weaker than QCD (-3.89): a monotone switch-on completes before z ~ 1 and leaves w = -1 today; the data also reward the slight
  peak around z ~ 0.5 and fade since (w just above -1 now), which QCD's H-factor and the particle-making rate provide.
Reading: "the reactor goes critical when gravity weakens" fits about as well as LambdaCDM but not better once its two numbers are
paid for. A switch-on alone is not enough; the hint needs a switch-on PLUS a slight decline since z ~ 0.5. Void test not run.

## v328 (pre-registered, code/overshoot_predeclared.md, SHA on file; code/overshoot.py, overshoot.json): overshoot and settle - O1 PASS (narrow), with a caveat
Threshold switch-on driving a damped spring (reactor going critical, then settling); three extra numbers.
- O1 PASS (just): delta chi2 -8.16, delta AIC -2.16 (bar -2). Best: period 10.5 Gyr, damping ratio 0.60 (under-damped: it overshoots),
  peak 1.10 x today's at z 0.63, then settles; dark energy 0.50 x today's at z 2, 0.19 at z 3.
- CAVEAT: the threshold z_th sits at the edge of its range (6.0): the fit wants the switch as EARLY as allowed, so the gravity
  threshold is not doing the work - the spring's period and damping make the bump. The shape matches the 4 Dec model's (peak 1.10 at
  z 0.63) almost exactly.
- Ranking (delta AIC): QCD -3.89, particle-making -3.61, 4 Dec model -2.92, overshoot-settle -2.16, threshold alone +0.70.
Reading: "overshoot then settle" reproduces the bump the data reward, but the timing comes from a ~10 Gyr ringing time, not from
gravity weakening past a threshold; with three numbers it ranks fourth. Not adopted.

## v329 (pre-registered, code/voidthresh_predeclared.md, SHA on file; code/voidthresh.py, voidthresh.json): local threshold and voids - UNOBSERVABLE
With translation switching on at a LOCAL density threshold (v327's calibration):
- V1 UNOBSERVABLE: extra void expansion today dH/H = 5e-5 (typical void) to 6e-5 (deep void) - today both voids and the mean sit far
  below the threshold, so translation is fully on in both. Ordinary gravity's void effect is 0.08-0.13, ~2,000x larger.
- The difference peaked near z ~ 2 (0.4-0.6%), when the mean density was near the threshold; the integrated extra stretch since z = 3
  is 0.2-0.3%.
- Dense regions: inside clusters (density ~200x mean) translation would still be almost OFF (2% of the mean) - but bound clusters do
  not expand anyway, so this is invisible too.
Reading: the local version is consistent but has no visible signature today. The switch-on line is complete: the data reward a
peak-and-settle shape (v325-v328) without telling us its trigger.

## v330 (pre-registered, code/growthtb_predeclared.md, SHA on file; code/growthtb.py, growthtb.json): growth tie-break - DECISIVE: the 4 Dec model
Same linear-growth code for all; amplitude fixed in the early universe; SDSS DR16 f sigma8 (4 points) + DES Y6 S8 0.789 +- 0.012.
| model | background dchi2 | growth dchi2 | total | S8 |
| LambdaCDM | 0 | 0 | 0 | 0.812 |
| QCD (v283) | -7.89 | +11.55 | +3.67 | 0.837 |
| particle-making rate (v310) | -7.61 | +9.14 | +1.53 | 0.833 |
| 4 Dec clumping switch-on + dark-matter drain | -6.92 | -4.15 | -11.06 | 0.789 |
| overshoot-and-settle (v328) | -8.16 | +13.71 | +5.54 | 0.841 |
- G1 DECISIVE (spread 17.9): the dark-energy-only mechanisms make dark energy weaker in the past, which LETS structure grow MORE (S8 up
  to 0.83-0.84) and the growth data punish it; the 4 Dec model removes ~10% of dark matter into the tension, so clustering is weaker
  (S8 0.789, exactly DES's value) and growth improves.
- Total with growth: the 4 Dec model -11.06 (2 numbers: delta AIC -7.06); every other mechanism ends WORSE than LambdaCDM.
- CAVEATS: (1) the 4 Dec model's family was chosen on 3-4 Dec using a fit that included growth data (DES S8) - not an independent
  confirmation; (2) the growth amplitude ignores ~1% transfer-function differences; (3) S8 values differ between surveys (the "S8
  tension" is itself debated); (4) linear growth only.
Reading: if DESI's hint is real, the growth data favour a mechanism that drains dark matter into the expansion-driving tension as
structure forms - the user's picture of translation switched on by clumping - over dark energy changing on its own.

## v331 (pre-registered, code/indepgrowth_predeclared.md, SHA on file; code/indepgrowth.py, indepgrowth.json): independent growth check - INCONCLUSIVE (leaning against)
Data the 4 Dec model never saw: KiDS-Legacy S8 = 0.815 +0.016 -0.021 and ACT DR6 CMB lensing S8_CMBL = 0.818 +- 0.022.
| model | S8 | S8_CMBL | independent delta chi2 vs LambdaCDM |
| LambdaCDM | 0.812 | 0.809 | 0 |
| QCD | 0.837 | 0.828 | +1.48 |
| particle-making rate | 0.833 | 0.824 | +0.86 |
| 4 Dec drain | 0.789 | 0.799 | +2.60 (KiDS pull -1.4 sigma, ACT -0.9 sigma) |
| overshoot | 0.841 | 0.831 | +2.15 |
- I1 INCONCLUSIVE (+2.60: between the confirm bar 0 and refute bar +4), leaning against: independent lensing sits at ~0.815-0.82,
  between the 4 Dec model's 0.79 and the dark-energy-only mechanisms' 0.83-0.84, and closest to LambdaCDM.
- Reported: ACT x DESI Legacy galaxies (S8 0.772 +- 0.040) favours the 4 Dec model (pull +0.4 vs LambdaCDM's +1.0); ACT + SPT + Planck
  lensing (0.825) disfavours it (-1.9 sigma).
Reading: v330's growth win does not carry over cleanly to independent data. Galaxy lensing (KiDS-Legacy) and CMB lensing now sit close
to LambdaCDM; DES Y6's lower S8 drove much of v330's preference. Euclid's first lensing results will decide. The 4 Dec model stays a
rival, not the leader.

## v332 (pre-registered, code/euclidtable_predeclared.md, SHA on file; code/euclidtable.py, euclidtable.json): Euclid decision table - DECISIVE for classes
Five frozen v330 fits, same growth code. Separation = |difference| >= 3 x assumed survey sigma.
| model | S8 | f sigma8(0.5) | D_H/r_d(2.33) vs LCDM |
|---|---|---|---|
| LambdaCDM (constant tension) | 0.812 | 0.528 | - |
| 4 Dec drain | 0.789 | 0.454 | +1.52% |
| particle rate | 0.833 | 0.472 | +0.74% |
| QCD | 0.837 | 0.475 | +1.12% |
| overshoot | 0.841 | 0.474 | +1.38% |
- E1 PASS: class gaps 0.024 (drain-constant) and 0.021 (constant-particle rate); needs sigma(S8) <= 0.007. Euclid (0.002-0.004
  assumed) splits the classes at 5-10 sigma; today's ~0.012 cannot.
- E2 FAIL: QCD, particle rate and overshoot differ by <= 0.004 in S8 and <= 0.5% in every f sigma8 and BAO bin. Unseparable.
- E3 FAIL: z 2.33 expansion sits 0.7-1.5% from LambdaCDM in D_H, D_M <= 0.1%; DESI final (~0.7%) gets at most 2.2 sigma.
- Found: f sigma8 at z 0.5-0.9 is 7-16% below LambdaCDM for every drift fit (lower matter density + less growth) - a second,
  independent drift-vs-constant check at 2% per bin. Drain vs dark-energy-only by f sigma8: ~4%, needs 6%: not separable.
Decision: prediction 9 now has dated targets. If a drift is confirmed, Gyre can say "drain" or "dark energy on its own", never which
one of the three dark-energy-only stories.

## v333 (pre-registered, code/fingerprint_predeclared.md, SHA on file; code/fingerprint.py, fingerprint.json): fingerprint scan - PARTIAL
| mechanism | w0 (today) | H(z=4) km/s/Mpc | 20-yr drift z=0.5 / z=4 (cm/s) | ISW vs LCDM |
|---|---|---|---|---|
| LambdaCDM | -1.000 | 427.1 | 5.22 / -10.40 | 1.00 |
| QCD | -0.938 | 426.4 | 4.46 / -10.63 | 1.01 |
| particle rate | -0.893 | 427.3 | 4.44 / -10.82 | 1.02 |
| overshoot | -0.988 | 427.1 | 4.34 / -10.65 | 1.00 |
- Only w0 carries information: particle rate vs overshoot 4.8 sigma at sigma(w0) = 0.02; QCD vs either 2.3-2.5 sigma.
- Everything else is below 0.4 sigma: the mechanisms only differ where dark energy matters, and that is the window DESI already pins.
- Caveat: surveys measure w averaged over z 0-0.5, not the instantaneous w(0); the 0.02 assumption is generous.
Reading: the drift class is decidable (v332); inside it, today's slope can at best split particle-making from overshoot. QCD stays
between them. The mechanism is not a measurable property of the expansion; it would need micro-physics Gyre does not give these
stories (uniform tension, no couplings).
