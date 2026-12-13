# Gyre framework - analysis code handoff

Python fitting code for the speculative "gyre" dark-energy framework.
Data (not included; re-download in a new session):
- DESI DR2 BAO: CobayaSampler/bao_data repo (desi_bao_dr2), expected at /tmp/bao_data/desi_bao_dr2/
- Pantheon+: PantheonPlusSH0ES/DataRelease, expected at /tmp/DataRelease/Pantheon+_Data/4_DISTANCES_AND_COVAR/
- Union3, DES-Y5, DES-Dovekie: see cosmo.set_sn() for paths
Planck 2018 distance priors (R, lA, omega_b) are hard-coded in cosmo.py.

Key files
- cosmo.py            core: data loading, Model class (lcdm, cpl, pipe, ivac, pngb, ...), chi2_bao/cmb/sn
- shadow.py           FLAGSHIP: clumpiness-opened exchange with dark matter, flow momentum (section 52/71)
- shadow_s8.py        flagship fit with S8 prior, any supernova catalogue
- shcal_prep.py / shcal_run.py   calibrated noise test for flagship
- tipping.py, knottrig.py, reion.py, reion2.py   timing / trigger models (sections 67-70)
- instant.py, bhde.py, bhcomb.py, curv.py        instant-rate, black-hole, curvature tests
- flagship.py         rejected v1 (whole rise from dark matter)
- mocks_prep.py / cal_*.py  calibration machinery; growth.py, shadow_growth.py, flag_growth.py  growth checks
- *.json              saved fit results
- iso/                isotope-shift (King plot) tests; wzu/ Wang-Zhu-Unruh averaging
Docs: summary https://claude.ai/artifact/7dT4uXX6Esa4qYgVPM3k3Q ; working notes https://claude.ai/artifact/HG4hnkGHyXhTscvStgp1Ga

## Step 1 - full CMB fit (done 2026-12-03), folder fullcmb/
- fullcmb.py: CAMB + Cobaya Planck 2018 likelihoods (lowl.TT, lowl.EE_sroll2, plik-lite TTTEEE native, lensing native)
  + DESI DR2 BAO + Pantheon+ from one CAMB run. Gyre models enter as tabulated w(a), DarkEnergyPPF.
- fit.py: `python fit.py {lcdm|pipe|flag} x MAXFUN [A|B]` (Py-BOBYQA, scaled params). results_step1.json = best fits.
- Setup: pip install camb cobaya Py-BOBYQA; cobaya-install planck_2018_lowl.TT planck_2018_lowl.EE_sroll2
  planck_2018_highl_plik.TTTEEE_lite_native -p /tmp/packages. Lensing data: git clone --branch v2.1
  CobayaSampler/planck_supp_data_and_covmats into /tmp/packages/data/ and write v2.1 to its version.dat
  (release tarball download is blocked by the sandbox proxy).
- Results: constant 2410.69, pipeline 2398.64, flagship 2398.61 (second valley 2398.89 drains 16% DM; effective-fluid
  CAMB treatment cannot see that in lensing - fix in step 2).

## Step 2 - joint growth fit (done 2026-12-03), folder joint/
- joint.py: step-1 likelihood + SDSS DR16 fs8 (z 0.38/0.51/0.698/1.48, marginal block of the DMDHfs8 covariances in
  CobayaSampler/bao_data) + DES Y6 3x2pt S8 = 0.789 +/- 0.012. Growth uses TRUE matter content (flagship DM loss),
  sigma8 from CAMB scaled by D_true/D_eff, Planck lensing pp rescaled by kernel-weighted (phi_true/phi_eff)^2.
- fit2.py KIND CATALOGUE START MAXFUN [start.json]; queue.sh runs a list. SN data: git clone CobayaSampler/sn_data to /tmp/sn_data.
- det_<catalogue>.json: best fits with S8, fs8, DE shape, DM change. pant_best.json: Pantheon+ start points.
- calib2.py builds the proxy grid (compressed CMB + growth, analytic amplitude); calib2_run.py 1000 runs the mocks.
- Results (Delta chi2 vs constant): flagship -14.1 / -13.9 / -17.4 / -13.0 (Pantheon+ / Union3 / DES-Y5 / Dovekie);
  pipeline -7.1 / -6.7 / -11.6 / -6.8. Calibrated (proxy): flagship p = 0.006 (2.75 sigma), pipeline p = 0.071 (1.8 sigma).
  Flagship DM change -7 to -10% (valley -2% to -16% nearly flat); DE at z = 2: 54-64%; S8 0.79.
- Paths: scripts assume code in /home/claude/soup_src and /home/claude/work; edit sys.path lines if moved.

## Step 3 - derived timing rule (done 2026-12-03), folder step3/
- drivers.py: flagship exchange (spring: drive, momentum, damping; DM loses a^3 dy) with derived drives, 2 fitted numbers
  (k, tau): 'c' Press-Schechter collapsed fraction >1e8 Msun/h (sigma=5.69), 'h' horizon area (H0/H)^2, 'b' BH entropy
  (rho_BH^2 from Madau-Dickinson SFR), 'b1' BH mass, 'hc' horizon x clumping, 'e' constant stiffness from the flash.
- quick3.py KIND: fast screen (compressed CMB + BAO + Pantheon+ + growth). fit3.py drv_KIND CAT MAXFUN: full joint fit.
- WINNER 'c' (clumping): full joint chi2 2403.39 vs constant 2417.50 (Delta -14.1, same as 3-number flagship);
  k 5.76, tau 3.62 Gyr; DE 10% at z 4.4 (1.37 Gyr), 50% at z 2.7; peak 1.107 at z 0.63; DE(z=2) 45%; DM -10.2%; S8 0.789.
  Calibrated (calib3_run.py, proxy): p = 0.001, ~3.3 sigma.
- Elastic-from-flash 'e': screen -9.5 but full Planck +5.9 (worse than constant); rings to 1.31x today at z ~4.

## Step 4 - neutrino floor (done 2026-12-04), folder step4/
- cosmo.WNU (omega_nu h^2) is now a module variable (was hard-coded 0.000645); drivers.py and joint.py read it,
  CAMB mnu = WNU * 93.14. fit4.py drv_c|lcdm MAXFUN [fixed_sum_eV].
- Floor from step-3 winner: free-light Omega 0.716, rho^(1/4) = 2.28 meV.
- Pictures -> lightest nu / sum (NuFIT 6.0 splittings, normal ordering): m^4: 2.3 / 61 meV; phase-space filling
  (Majorana/Dirac): 5.0/4.2 -> 65/64 meV; Coleman-Weinberg (Majorana/Dirac): 8.7/7.3 -> 72/69 meV.
- Profile (clumping rule, all else refit): Sum 60 meV best; 100 meV +0.8; 150 meV +3.8 (~95% limit).
  Constant DE prefers 34 meV (below oscillation minimum 59 meV).

## Step 5 - cancellation (done 2026-12-04), folder step5/
- Argument (q-theory, Klinkhamer-Volovik): self-sustained medium relaxes to zero pressure -> zero gravitating vacuum
  energy for all equilibrated knots; residue from the late-settling lightest neutrino (non-relativistic at z ~3.4 / 8.5 /
  15.5 for m1 = 2.3 / 5.0 / 8.7 meV). Written in the summary doc with derived vs assumed.
- Neutrino-timed drive screens (drivers.py kind 'n<meV>', S = 1 - 3 w_nu): m1 2.3 meV Delta chi2 -9.5 (screen),
  5.0 meV -5.5; clumping -10.9. Clumping stays the working rule.
## Track K - knots as throats (started 2026-12-04)
- throats.py: unit-charge throat r_Q = sqrt(alpha) l_P exactly; charged particles r_Q/r_M = 1e18-1e21 (horizonless);
  neutrinos no charge throat. Prediction: alpha constant, not tracking DE history (ESPRESSO |da/a| < 5.7 ppm, z 1.15).

## Step 6 - model-search penalty (done 2026-12-04), folder step6/
- calib6_run.py 4000: proxy mocks; clumping alone p=0.0025 (3.0 sigma); best-of-3 survivors p=0.0073 (2.7 sigma);
  Bonferroni ~10 effective p~0.025 (2.2 sigma), 30 p~0.075 (1.8 sigma). AIC -10.1, BIC +1.4 (N~2280).
- Evidence (proxy): LCDM nested lnZ -711.57+/-0.17, Laplace -711.73; clumping Laplace -711.63 -> B ~1.1 (tie).
  Nested run for clumping stopped at 48k evals (flat k-tau direction). Priors in evid.py.
## Step 7 - final write-up (done 2026-12-04)
- Summary doc: "Where the framework stands" claim-status table near the top (tested / predicted / pinned),
  current numbers, kill criteria, next steps.

## Follow-up - deriving strength and momentum (2026-12-04), folder followup/
- drivers.py kind 'cH': momentum = c/H. quick7.py cH -> c=0.66, chi2 1400.9 (worse than 1399.5); cH1 (c=1) 1418.3 fails.
- prof7.py: momentum profile 1.5/2.5/3.6/5/7/10 Gyr -> chi2 1404.8/1400.7/1399.5/1401.0/1432/1442; strength ~1.6 x momentum[Gyr].
- lap7.py: ln B vs constant if momentum predicted 1.6; if both predicted 5.4 (upper estimates).
- field.py / quick8.py: free light as a field in a well opened by clumping, damping g*H. g=3 (Hubble friction): chi2 1411.7
  (m 19 H0, overshoot 1.02x) - worse than constant; g free -> 3.4, chi2 1405.2, no overshoot. Conclusion: overshoot needs an
  intrinsic relaxation time (~2.5-5 Gyr), not Hubble friction; rules out quintessence-type damping.

## Accuracy follow-up (2026-12-04), folder accuracy/
- sens.py: lensing correction 1.5% for clumping rule; x3 -> +0.8 chi2, x5 -> +4.7 (fixed params). Flagship negligible.
- mcmc.py (emcee 24x700 on proxy, tau_int ~30) -> chain.npy; post.py: ranges (post_result.json 'proxy').
  DE(z=2) 46% (68% 44-51, 95% 42-59); peak 1.07 (1.03-1.14); DM -9.4% (-13.8..-5.3); S8 0.790; tau 3.0 Gyr (2.1-4.3).
  Full-likelihood reweighting failed (ESS 3/160) - ignore 'full_reweighted'.
- pr4.py: Planck PR4 lensing (pip install -e github carronj/planck_PR4_lensing). fitP.py / fitPl.py:
  clumping 2403.33 vs constant 2417.12 (Delta -13.8). ACT DR6 lensing data host and PR4 high-ell release blocked here.

## Particle / throat consequences (2026-12-04)
- mbb.py: normal ordering, NuFIT 6.0-like mixing: m1 2.3/5.0/8.7 meV -> m_bb 0.03-5.4 / 0.01-7.5 / 1.1-10.7 meV;
  m_beta 9.1-12.4 meV. Throat picture: neutrinos flux-free -> Majorana; signal above ~11 meV falsifies.
- Summary doc: "Particles and throat flux" table (WGC-like superextremality, exact neutrality, neutrino charge 0,
  Majorana, e/3 flux unit) + black-hole tether constraint (cosmological coupling k disfavoured at 3).

## Neutrino-set relaxation time (2026-12-04), folder followup/
- Rule: relaxation time = 1/H at z_nr where the lightest neutrino becomes non-relativistic (<p> = 3.15 T_nu = m1).
  nutau.json: m^4 picture m1 2.28 meV -> z_nr 3.32 -> 2.81 Gyr; others 0.38-1.15 Gyr.
- fixtau.py (proxy, strength refit): 2.81 Gyr chi2 1400.0 (free 1399.5); 1.15/0.88/0.38 Gyr ~1406.3-1406.7.
- lap9.py: ln B vs constant = 1.69 (B ~5.4) with tau fixed at 2.81 (vs 0.1 both fitted). Worst-case look-elsewhere /4.
- fitT.py 2.81: full joint chi2 2404.03 (free 2403.39, constant 2417.50): Delta -13.5 with one fitted number.
- Strength (tau fixed 2.81): profile k 3.0/3.5/4.0/4.5/4.88/5.5/6.5/8.0 -> chi2 1440/1427/1412/1402/1400/1403/1408/1414 (proxy).
  Pre-declared k = wc/wb (~5.4): proxy 1402.9 (+2.9), full 2406.91 (constant 2417.50); ln B 3.7 if right (lap10). Lead only.

## Knot stability toy model (2026-12-04)
- Neutral spin-1/2 ring, energy hbar c/2R + (4pi/3) B R^3 with B = floor rho (2.28 meV)^4: stable at R = 38.7 um,
  mass 2.55 meV (spin part; = (8pi)^(1/4)/2 x floor) or 3.40 meV (total). Relaxation 1/H(z_nr): 2.39 Gyr -> proxy chi2 1401.0;
  1.56 Gyr -> 1404.5 (fixtau.py). Electron would need internal tension ~1e33 x free medium.

## Growing neutrino mass, nugget check, prediction addendum (4 Dec, v15) — folder growing_mass/
mavan.py <m0_meV> <tag> [y|de]: lightest-neutrino mass m1(z) = m0 (y/y0)^(1/4) tracks the free medium; timing tau = 1/H(z_nr)
solved self-consistently with the proxy fit (run from the main code folder). mavan_summary.json: floor 2.28 meV -> tau 3.66 Gyr
(chi2 1399.48); knot 2.55 meV -> 3.33 Gyr (1399.49); free-tau optimum 3.52 Gyr (1399.46); old fixed-mass rule 2.81 Gyr (1400.02).
nugget.json: feedback beta vs thermal c_s^2 per neutrino (lightest safe ~940x; heaviest unstable if it tracked the free medium).
addendum.py / addendum_numbers.json: predictions recomputed at tau 3.2-3.8 Gyr; soup_predictions_addendum_2026-12-04.md.

gen_rules_predeclared.md / gen_rules.json: pre-declared knot-number rules for heavier neutrino masses (all fail).

## Shimmer (4 Dec) — folder shimmer/
shimmer.py <tau> <tag>: dark-energy sound speed in the growth equation (quasi-static); scan log10 c_s^2 = 0..-8. Fully soft costs delta chi2 +0.25: unconstrained.
flux_rules_predeclared.md / flux_rules.json: three flux forms (spreading, trapped tube, self-stiffening), one number each fitted to m2; all under-predict m3.
depth_rules_predeclared.md / depth_rules.json: equal-rung depth (tunnelling / localised) rules; closest = tunnelling, heaviest nu 30% low (fail).
warp_rules_predeclared.md / warp_down.json: scale-consistent down-quark comparison, mixing-angle m1 values, graded-warp test (single warp fails).
similarity_rules_predeclared.md / similarity.py / similarity.json: sphere-similarity rule for masses + mixing; 5/8 mass steps within 10%, mixing fails (declared test failed).
blend_rules_predeclared.md / blend.json: equal-diagonal blend rule (fails: electron-flavour diagonal capped at 5.3 vs 20.5 meV) and Koide check (fails).
excite_run_predeclared.md / excite_run.json: breathing-mode excited states (fail) and unification-scale step patterns (fail).
decay_rules_predeclared.md / decay.json: bookkeeping decay-scale rules (weak scale predicted 6e18 or 3700 GeV vs 246; fail).

## Model-free z=2 check + forecast (4 Dec) — folder forecast/
recon.py: free DE nodes z=0.5-3, profile of z=2 node (45% vs 100%: dchi2 0.4 today). forecast.py: mock BAO from model, shrink covariance; 3 sigma needs ~0.27x DR2 errors.
lya_ap.py <rho>: swaps DR2 Lya BAO for joint Lya AP+BAO (arXiv:2607.27410); model DH at z=2.33 pulls +1.9 sigma; overall dchi2 -10.0 (-8.4 uncorrelated), was -10.9.
fitLy.py <lcdm|gyre> <old|new> <maxfun> + lyapatch.py: full-likelihood refit with joint Lya AP+BAO; fullLy.json: dchi2 -14.2 (old point) / -11.2 (new point).

## Knot simulation (4 Dec) — folder knot/
knot.py <N> <L> <full|light> <iters> <tag> <cfl>: Faddeev-Skyrme (Ranada light + stiffness) Hopfion gradient flow; E2 forward differences (blocks grid zigzag escape), E4 central. Q=1 knot: E 1.2039 (published 1.204), Q steady, size 1.40; light-only spreads.
throat_predeclared.md / throat.json: hedgehog throat charge exact (pass); stiffness confines it linearly (fail, force 5e11 x Coulomb at 1 m for m_f stiffness); no neutral throat (fail).
gauged_throat_predeclared.md / gauged_throat.json: 't Hooft-Polyakov-style throat: finite energy (1.7866 with tail), charge exact; mass 1.2 meV or 133 GeV vs 0.511 MeV (fail).
zeromode_predeclared.md / zeromode.json: Jackiw-Rebbi zero mode on the gauged throat: exists for all couplings, survives deformation; electron lightness technically natural, value not derived.
binding.py <N> <L> + binding_predeclared.md: isospin-1/2 ripple in throat background on 3D lattice: levels 2,4,2-fold (spin 1/2 from isospin, pass) but no level below vacuum threshold (no binding, fail).
size_predeclared.md / size.json: g-2 and LHC excited-lepton limits require the throat-bound state coupling G' >= 28-36 (strong coupling, alpha-like ~27-43); excited leptons predicted near the gap edge >= 4.5-5.7 TeV.
dirac_predeclared.md / dirac.json: Dirac-dual coupling alpha_m = 1/(4 alpha) = 34.3 -> G' 31.8, radius 6.7e-20 m, muon delta a ~128e-11, excited leptons ~5.1 TeV (LHC limit 5.7).
dm_predeclared.md / dm.json: neutral-knot dark matter at 246 GeV stiffness, c4=1: 132 TeV, Omega h2 0.095 (pass). quark_predeclared.md / quark.json: throat string tension with f_pi 0.55x lattice (fail, factor 2); Witten effect theta=2pi/3 gives -1/3, +2/3.
exch.py <EXCH> (+ drivers.py with EXCH switch, default 1): refit with DM exchange 100/50/0%: dchi2 -10.0 / -1.8 / +7.2 (tau fixed). Exchange essential; annihilation and binding release 1e-14..1e-5 of DM energy vs 0.11 needed.
screen_predeclared.md / screen.json: DM-loss reinterpreted as gravity screening mu(a): exactly equivalent for data used; DM sloshes 1.00->0.91->1.16->0.89; E_G predictions; Solar-System screening >9e3 needed.
eg_predeclared.md / eg.json: E_G vs Wenzl 2024 (ACT+Planck x BOSS) and Blake 2016: const chi2 1.22, screen-motion-only 2.79, screen-both 4.60 (both allowed, threshold +4).
switchfit.py + switch_predeclared.md / switch.json: gravity shift applied only to uncollapsed matter (halos >1e8 screened): dchi2 -6.3 (tau 3.657), survives; mu_eff swing -4%..+3%.
void_predeclared.md / void.json: unshielded void growth rate vs mean: +0.5% (z .3), -1.2% (.57), -1.8% (.8); dwarfs below 1e8 Msun/h host no stars, so dwarf test impossible.
fitSw.py / fullSw.json: shielded model, full likelihood: chi2 2411.89 vs constant 2418.78 (dchi2 -6.9).

## Gravity from knots (6 Dec) — folder gravity/
gravity_predeclared.md / gravity.json: refractive (polarizable-vacuum) pull on light-knots: GM/r^2 for any knot, light bending 1.752 arcsec, clock rate 1-GM/rc^2; wave-type counting: only relabelling-invariant strain gives 2 tensor modes.
gravity2_predeclared.md / gravity2.json: one metric -c2dt2/K + K dx2: beta=gamma=1, Mercury 42.98 arcsec/cy (pass); G from Sakharov 1e34-1e62 too strong, holographic route circular (fail).

## Step: strength of gravity (2026-12-06)
gravity/strength_predeclared.md (SHA 3ad83e54...09531), strength.py -> strength.json.
S1 horizon-set G FAIL (Gdot ~860x LLR); S2 baryon-count G FAIL (~720x); S3 exp(k/alpha) numerology FAIL;
S4 G = 1/(4 x bit density of the 2D sea): reformulation PASS (bit spacing 2 l_P, 4.7e104 bits/s written at horizon);
S5 neutrino link: m1 implied 2.24 vs 2.28 meV, circular until m1 measured; predicts sum m_nu ~ 61 meV.

## Step: packing of the sea's bits (2026-12-06)
gravity/packing_predeclared.md (SHA 12d70941...e810). packing.py (lattices + first random run), jam2.py (FIRE jamming, N=10000), anal2.py.
Square: distance anisotropy 31% (binned) FAIL; hexagonal 10% FAIL; both P2 pass.
Random jammed (identical circles): phi_J=0.867, freezes into randomly oriented hex grains (86% locally crystalline);
P1 1.3% PASS, P2 0.06% PASS, P3 r=1.051 l_P FAIL (5.07% vs 5% bound; phi_J protocol-dependent).
First random run was under-compressed (phi 0.70, relaxation not converged): P1 2.1% - superseded, kept in packing.json.

## Step: CosMIn (4pi information budget) for the gyre (2026-12-06)
gravity/cosmin_predeclared.md (SHA 7a4ab177...7de4), cosmin.py -> cosmin.json.
C1 PASS: LCDM mu=1.0001 at V^1/4=1.16e15 GeV (reproduces Padmanabhan & Padmanabhan 2013).
C2 PASS: gyre mu differs by 1.6e-4; required V^1/4 = 1.14e15 GeV (ratio 0.99). Weak discriminator: count is dominated by the early radiation era.
C3 registered: r ~ 1.5e-6 (3.8e-6 with g*=106.75); falsified by B-mode detection r > 1e-3 (instant reheating assumed).

## Step: what's left - why 4pi, why the inflation energy (2026-12-06)
gravity/left_predeclared.md (SHA fc9a6967...877f), left.py -> left.json.
W1 budget = one ball's surface, mu=(r/L_P)^2. Allowed window mu in [0.337,1.042]. Allowed: square/nat (mu=1, 1.14e15 GeV), square/bit (1.5e7),
  hex/bit (8.4e9), random/bit (mu=0.765, V^1/4=1.0e9 GeV). Excluded: all dof-unit combos (below BBN), hex/nat and random/nat (above B-mode limit).
  PASS (random packing allowed in bit units). Weak: 4 of 9 combos land in a wide window.
W2 at mu=1: Starobinsky FAIL (needs mu=1.033), small-field quartic hilltop FAIL (n_s 0.945-0.950), alpha-attractor fits with alpha = 3.2e-4 to 4.7e-4 (registered).

## Step: bits vs nats, low-scale inflation (2026-12-06)
gravity/bits_predeclared.md (SHA 35e63122...0f7e), bits.json.
X1 PASS: with integer states per ball and the one-ball budget, only k=2 (bits) is allowed for the random packing (mu 0.74-0.77; k=3 gives 1.17-1.22, excluded).
X2 inflation V^1/4 = 2.5e8-1.2e9 GeV, H = 0.015-0.35 GeV, N* ~ 39-40. Plateau/alpha-attractor n_s = 0.948-0.950: FAIL (>3 sigma). Needs eta ~ -0.0175 at tiny epsilon (inflection/saddle type).
X3 FAIL: T_RH <= 5e8 GeV < 1e9: hierarchical thermal leptogenesis not viable; baryon asymmetry needs another route.
X4 MSSM flat-direction (saddle) inflation: H 1-10 GeV (V^1/4 2-6.5e9 GeV), same class, a factor 2-25 higher in V^1/4.

## Step: matter excess from knot handedness (2026-12-06)
gravity/baryo_predeclared.md (SHA 010ace28...2ce3), baryo.json. Calibrated on Kamada & Long 2016, linear-in-helicity assumption (factor ~10 uncertain).
B1 FAIL: thermal-size single-flux knots give n_B/s ~1e-13 (~900x short).
B2 PASS: knots coherent over >= 3.9e4 thermal lengths (2e-5 of the Hubble length) carrying 10% of the energy as field, nearly all one handedness.
B3 PASS: leftover helical intergalactic field ~2.8e-14 G at ~2.8 pc, above the blazar bound (~6e-15 G at that scale).
Caveat: helicity-decay efficiency under active revision (2025-26 gauge-invariant reassessments; one 2025 study argues EW-epoch helical fields cannot be today's IGMF).

## Step: recheck vs arXiv:2504.07937 (2026-12-06)
gravity/baryo2_predeclared.md, baryo2.json. B4 PASS only with knots >= 4.6e5 thermal lengths at tying (B2 minimum was 12x too small). B5 marginal vs HESS+Fermi, passes conservative bound.

## Step: mass as displacement (2026-12-06)
particles/mass_disp_predeclared.md (SHA 040fca5c...0416), mass_disp.json. sqrt(m)=displacement, 3 directions 120 deg + equipartition (k=sqrt2) = Koide (not blind).
M1 tau 1776.97 vs 1776.93+-0.09 PASS; M2 delta 0.2222248+-6e-6 vs 2/9=theta/(3pi) PASS (Brannen noted 2/9; theta link post hoc); M3 neutrinos Q=0.457 PASS; A^2=313.85 MeV.
Paper: new Section 7 Gravity from the medium; lepton paragraph in Sec 6; sections renumbered 8-11; 9 refs added.

## Step: displacement rule on quarks (2026-12-06)
particles/quark_disp_predeclared.md (SHA 3db68602...a443), quark_disp.json. FAIL: up Q=0.888 (k needs 1.82), down Q=0.748 (k 1.58). Leptons obey Q=2/3 only with pole masses (running at MZ: 0.6678). Post-hoc, not counted: c,b,t pole masses Q=0.649.

## Step: quark flicker rule + rolling-twist handedness (2026-12-06)
particles/flicker_predeclared.md (SHA 14df8b46...dcc): F2 FAIL (0 sign-flip hits at M_Z vs 1.1 expected by chance); F3 common flux-tube offset not universal (2.2 GeV up vs 18 MeV down).
particles/theta_roll_predeclared.md (SHA 24c29933...b12): H1 FAIL (xi 5.7 vs 16.5 needed; would need dtheta/dN ~6.0, about one full turn per e-fold - post hoc, not counted); H2 PASS (Hubble-size knots 1.7e9 thermal lengths).

## Step: one full turn per e-fold (2026-12-06)
particles/fullturn_predeclared.md, fullturn.json. Derivation: Hubble-sized Hopf knots => dtheta/dN = 2pi. T1 FAIL: hypercharge coupling at T_RH (1/alpha_Y = 82) gives xi = 10.2 vs 16.5 needed; photon coupling (1/137) would give 17.1 but only applies after EW breaking.

## Step: strained twist + cosmic birefringence (2026-12-06)
particles/twiststrain_predeclared.md (SHA 4f2c6691...f941), twiststrain.json. NOT blind (birefringence data seen first).
S1 pass-as-worded (grid E4/E2=1.43 -> f 1.71>=1.61) but not robust: continuum virial E4=E2 gives conservative 1.50 (fail), full 2.0 (pass).
S2 PASS: beta = alpha/2 = 0.2091 deg (one full turn relaxed since recombination); pulls ACT -0.08, Planck+WMAP -1.41, PR4 -1.82. Sign not yet predicted. Falsifier: LiteBIRD/SO.

## Step: birefringence sign + saddle inflation (2026-12-06)
particles/sign_predeclared.md (SHA 5841fbfe...f579): FAIL - relaxing twist predicts beta = -0.209 deg; measured +0.2 to +0.34 (pulls -5.7 to -10). Alternative (late twist continues tying direction) gives +0.209 - not counted. Needs independent re-derivation of the 4-convention chain.
gravity/saddle_predeclared.md (SHA ea1731e4...17da): inflection ledge fits n_s=0.9649 at N*=40 with x=0.0327 (slope tuned: N*x = 0.83 pi/2); running alpha_s = -0.0046 (Planck -0.0045+-0.0067) PASS; ledge 96 e-folds PASS; r = 1.1e-30. Pure inflection (no slope) gives n_s = 0.90 (excluded).

## Step: twist released outward (2026-12-06)
particles/release_predeclared.md (SHA c51de78a...46af4), release.json. Not blind. R1 beta>0 (if sign chain holds); R2 beta_reion/beta_rec = 0.999 PASS (Planck: constant favoured); R3 registered: positive correlation of beta map with lensing/LSS; R4 puckering disfavoured.
Independent sign re-derivation (separate agent) confirms: release outward -> beta>0; relax -> beta<0 (~80%). particles/sign_check_independent.md

## Step: shadow + knot stiffness (2026-12-06)
gravity/open2_predeclared.md (SHA dbd488de...0fbf), open2.json.
G1 PASS: exponential one-geometry metric shadow b=2e m, delta=+0.046 vs EHT Sgr A* -0.08+-0.09 (1.4 sigma), -0.04 (1.0 sigma). No horizon in this metric; non-spinning.
W1 PASS: short-wave stiffness on relaxed knot <S> = 5.38 (energy-weighted), 4.74 (core volume) >> 1.61. Supersedes the E4/E2 full-vs-half estimate. New risk: helicity production saturates -> possible baryon overproduction (needs efficiency <~10%). Short-wave approximation used.

## Step: end-to-end matter yield (2026-12-06)
particles/yield_predeclared.md (SHA 2c66eaf4...50f1), yield.json. Strong-field eta = 0.6/(lambda T*) (arXiv:2504.07937). Y1 FAIL: peak-mode fields + full cascade underproduce (x0.003); bracket spans 0.0002 (Hubble, cascade) to 72 (peak, no cascade). Observed needs coherence 1.9e-4 of Hubble at tying with full cascade. No overproduction in the cascading case; outcome hinges on cascade efficiency.

## Step: knot pinning (2026-12-06)
particles/pinning_predeclared.md (SHA db5818c2...7004), pinning.json. K1 FAIL: Sweet-Parker (L ∝ t^4/7) yield 0.014x observed (fast 0.003x). Needed exponent 0.285. Post hoc, not counted: full pin then release at ~8e4 GeV gives the observed amount; gyre DM knots are 132 TeV.

## Step: DM knots pin then release (2026-12-06)
particles/dmrelease_predeclared.md (SHA 58cf54f7...e0fd), dmrelease.json. NOT blind (needed ~8e4 GeV known beforehand). D1 PASS: release at m/3 = 44 TeV gives 1.49x observed; at m: 0.72x; freeze-out m/25: 6.1x (fail). D2 PASS: ~1e22 knots per patch. Assumes neutral knots pin by linking.

## Step: unlinking barrier (2026-12-06)
particles/unlink_predeclared.md (SHA 22e4ed7f...b202), unlink.json. U1 grid hedgehog 0.73x analytic (cutoff ambiguity, FAIL as worded; irrelevant to U2). U2 FAIL: unlinking needs a hedgehog defect cut off at the bit scale -> barrier ~1.1e12 knot masses (1.4e17 GeV), E_b/T ~3e12 >> 30. Pinning is permanent if topological; if plasma reconnection lets lines slip, there is no pin. Either way the m/3 release (dmrelease D1) has no mechanism - withdrawn.

## Step: surface time dilation (2026-12-06)
particles/dilation_predeclared.md (SHA e2360a1b...7798), dilation.json. Not blind. T1 FAIL: stiffening S(T)=1+(T/m)^2/3 freezes merging above T~m but growth unchanged (22187 vs 22200) - yield 0.003x. T2 PASS (no effect on todays fields).
Insight: helical cascade is an attractor, L ~ (h t^2)^(1/3); early pauses are forgotten. Only total helicity h or physics near 130 GeV matters. Next: yield vs helicity (less twist -> smaller patches -> more matter, while staying strong-field).

## Step: supply cap / twist ceiling (2026-12-06)
particles/supply_predeclared.md (SHA 531d267b...e4bc), supply.json. S1 FAIL: best possible yield at any twist amount = 0.146x observed (at the strong/weak boundary, h ~2e-5 of saturated). S2 FAIL: dial-energy cap (f = V^1/4) gives 1.2e-5x (weak field). The matter shortfall (~7x at best) is within the conversion-efficiency uncertainty (~10x, 2025-26 reassessments) but not explained. Remaining lever: snowflake/dendritic patches (current helicity >> B^2/L).

## Step: echoes + ringdown (2026-12-06)
gravity/ringdown_predeclared.md (SHA d73afcf6...58e8), ringdown.json.
E1 PASS: echo delay ~10^(2.4e39) s (bit-scale cutoff) - no echoes, consistent with LIGO.
E2 FAIL: eikonal ringdown shift of the static exponential metric delta f220 = -4.4% (band -2.2 to -6.6%) vs GW250114 +0.02+-0.02 (90%): 3.5-5.3 sigma. Non-spinning approximation. The one-geometry exponential metric is excluded in the strong field; needs the full relabelling-symmetric dynamics (which must reduce to Kerr near merger remnants).

## Step: relabelling symmetry via Jacobson (2026-12-06)
gravity/relabel_predeclared.md (SHA 164dc8e7...51cf), relabel.json. Gyre gravity dynamics = Jacobson thermodynamic Einstein equations from the bit density; refraction metric kept for 1PN only.
J1 PASS (by construction): ringdown 0 vs 0.02+-0.02 (1.6 sigma), EHT within 1 sigma. Exponential-metric shadow prediction (+4.6%) withdrawn.
J2 PASS: waves on a triangular (hex) lattice have no linear term, phase deficit (ka)^2/32, anisotropy 1.7e-8 at ka=0.1 (6th order only). A single global hex sea is allowed for wave propagation; the earlier hop-count isotropy failure measured bit-counting distance, not light travel.
J3 PASS: quadratic LIV E_QG,2 ~ 2e19 GeV vs limits ~1e11.

## Step: patchy rotation (2026-12-06)
particles/patchy_predeclared.md (SHA 814ab91a...6082), patchy.json. Released twist traces collapsed structure (b=2, window = release history). D_L peaks at 1.5e-4 deg^2 near L~1000, ~180x below SPT-3G limit 0.027 -> P1 PASS. rms ~0.007 deg at L=100. Registered: positive beta x galaxy/lensing cross-correlation.

## Step: quark masses with flicker duty (2026-12-06)
particles/quark2_predeclared.md (SHA 69c3bf50...aad), quark2.json. Q1 FAIL: needed equipartition factor f(1/3)=1.24, f(2/3)=1.66, f(1)=1 is non-monotonic - no steadily varying rule in |q| fits leptons + both quark families. Q2 FAIL: delta_up = 0.0518 (pred 4/27=0.148), delta_down = 0.100 (pred 2/27=0.074). Quark masses (M_Z running) do not follow the lepton displacement pattern in any charge-only form.

## Step: flux tubes as cracks / dual superconductor (2026-12-06)
particles/dualsc_predeclared.md (SHA 7f8bea27...803), hashed BEFORE the lattice search. C1 FAIL: lattice SU(3) kappa = 0.178(21) (arXiv:1404.1172; earlier 0.243(88)) vs predicted [0.5,2]: QCD vacuum is type-I. Healing length 0.98 fm vs field reach 0.175 fm (ratio 5.6) - the gyre medium needs a second length scale.

## Step: second length scale, dual crack (2026-12-06)
particles/secondscale_predeclared.md (SHA 0bfd5b90...2018), secondscale.py/.json. Solver BPS check 1.0001. S1 FAIL: Dirac-dual coupling g=2pi/g_s with alpha_s=0.5, fitted to lattice lambda=0.175 fm and xi=0.983 fm, predicts sigma = 0.334 GeV^2 (sqrt 0.578 GeV), 1.89x the 0.176 target. Unscored range over alpha_s 0.3-1 and both conventions: 0.28x-3.8x (closest: 2pi/alpha_s=0.3 at 1.14x; 4pi/alpha_s=1 at 0.95x). Too sensitive to alpha_s to be predictive.

## Step: double crack ratio (2026-12-07)
particles/doublecrack_predeclared.md (SHA af7c9ef6...73af), doublecrack.py/.json. D1 FAIL: type-I crack (kappa 0.178) gives sigma_2/sigma_1 = 1.64 (1.71 after BPS-calibrated grid correction) vs lattice Casimir 2.25-2.5. A single-condensate dual crack cannot give Casimir scaling; the gyre strong sector needs non-Abelian structure (several interacting crack fields).

## Step: three-colour crack (2026-12-07)
particles/threecolour_predeclared.md (SHA 92adb7c9...7801), threecolour.py/.json. SU(3) dual GL with three condensates, kappa=0.178: sigma_adj/sigma_fund = 1.84 (N=700 vs 1400 agree to 0.2%) vs Casimir 2.25 -> T1 FAIL. Improves on the single crack (1.64) but type-I binding still keeps it below 2. Dual-GL fits cannot match lattice kappa and Casimir scaling together; the missing piece is non-Abelian (off-diagonal / gluon) dynamics beyond the crack picture.

## Step: junction (flicker) term (2026-12-07)
particles/junction_predeclared.md (SHA 6233c55e...67b3), junction.py/.json. J2 FAIL: adding the three-way junction term h(1-f1f2f3) at fixed kappa lowers sigma_adj/sigma_fund from 1.84 (h=0) to 1.75 (h=0.16); 2.25 never reached. Sextet stays 1.64-1.65 (Casimir 2.5). The crack (Abelian dual-GL) family cannot give Casimir scaling at lattice kappa. Next level: a genuinely non-Abelian medium (SU(3) flag-manifold order parameter, Faddeev-Niemi SU(3) knots).

## Step: three-colour medium compatibility (2026-12-07)
particles/compat_predeclared.md (SHA 28265992...6c5d), compat.json. R1 PASS: SU(2) in SU(3) embedding winding |w| = 1.0002 -> pi3(S^2) -> pi3(F2) is an isomorphism; DM knots stay topologically protected (mass may shift). R2 PASS: colour as 2-bit patterns; bit density and 4pi budget unchanged. R3: theta = 2pi/3 is the SU(3) centre element (Q = triality/3 mod 1). Remaining for the build: confinement of extra light modes; new knot types.

## Step: three-colour-frame (SU(3) flag) medium, 2D strings (2026-12-07)
particles/flag2d_predeclared.md (SHA f28fe64a...1997), flag2d*.py/.json. Fixes: forward differences (grid escape); adjoint built as two separated lumps. F1 FAIL: gluon/quark = 2.00 exactly (non-interacting lumps) at beta 0.2, 0.5; sextet/quark 1.88-1.90. beta=2 discarded (under-resolved). Lesson: classical ground-state cross-sections cap adjoint/quark at 2; Casimir 2.25 is a metastable intermediate-distance (quantum) property - string ratios are not a fair classical test. Next classical observables: glueball ratios from knotted flux loops, baryon Y-junction, healing ratio.

## Step: baryon Y-junction (2026-12-07)
particles/yjunction_predeclared.md (SHA ed65c913...e861), hashed before lookup. Integer string charges forbid a symmetric half-strength Delta; non-interacting legs give E = sigma L_min. Y1 PASS (lattice supports Y-ansatz), Y2 PASS (sigma_3Q ~= sigma_QQbar). Consistent with, not unique to, standard flux-tube models.

## Step: glueballs as knots (2026-12-07)
particles/glueball_predeclared.md (SHA f73a9700...9993), glueball.json, flagstab.py/.json, flag3d.py. Method change (disclosed): 3D relaxation unwound at N=32; used stability of the converged knot (all 6 out-of-slice perturbations raise E, quadratic) + published S^2 energies (Sutcliffe 2007: 1.204, 1.967). G1 FAIL: E2/E1 = 1.634 vs lattice m(2++)/m(0++) = 1.39(4). Post hoc: within 10% of m(0-+)/m(0++) = 1.50. Fairer next test: quantised rotational excitations of the Q=1 knot.

## Step: 2++ as spinning charge-1 knot (2026-12-07)
particles/spinknot_predeclared.md (SHA 1711cc32...9feb), spinknot.json. Transverse inertia I~ = 317 (code units). S1 FAIL: with knot thickness = lattice field reach 0.175 fm, spin-2 energy 1.87 GeV > M0 (ratio 2.08, not semiclassical); with healing length 0.983 fm ratio 1.03. Post hoc, not counted: 0.29 fm gives 1.39.

## Step: strong-force size from junction spacing (2026-12-07)
particles/junctionscale_predeclared.md (SHA 3e9f3e1e...63bb2), junctionscale.json. Not blind. Holographic equal-count spacing a = ((4/3) ln2 l_P^2 R_dS)^(1/3) = 3.42 fm (fixed by the de Sitter screen). Z1 FAIL: 3.5x the healing length 0.98 fm, 12x the needed knot thickness 0.29 fm; energy 58 MeV vs Lambda_QCD ~0.2-0.3 GeV. Right order of magnitude from Planck x horizon (61 decades apart) but not a match.

## Step: tesseract cells (2026-12-07)
particles/tesseract_predeclared.md (SHA see file list), tesseract.json. Corners shared by 16 cells -> one junction per cell; T1 FAIL: principled counts give 3.4 fm (3D) or ~0.04 mm (4D causal diamond, near the dark-energy length). The earlier corner/face/edge divisions double-count and are withdrawn.

## Step: colour from the hex sea three-group pattern (2026-12-07)
particles/z3seams_predeclared.md (SHA 5642f84e...3d1f), z3seams*.py, z3seams_final.json. Run 1 unsettled; run 2 with pre-placed domains (disclosed). Q1 PASS: seam energy exactly 2 per row (R^2 = 1.0) - seams act as strings. Q2 FAIL: a single Y-junction forms but angles 124/137/99 deg (need 120+-12) - perfect-lattice seam anisotropy; mosaic grains or thermal roughening untested.

## v54 — Quarks in the gaps (gap-network strings), 2026-12-07
- particles/gapnet_predeclared.md (SHA b53b461e), gapnet.py, gapnet.json: honeycomb gap network, strings on arms only.
  G1 kappa = sigma3Q/sigmaQQbar(apparent) = 0.990 PASS (window 0.90-1.10); G2 Y/Delta ratio 0.993 PASS; 120 deg junctions by construction.
- gapnet_control.py/json (post hoc): square grid kappa = 0.904 -> honeycomb clearly better, test only partly discriminating.
- Caveat: direction-dependent path cost +/-5%; needs gap spacing << hadron size.
- Disclosed: two code bugs fixed before results (2D cross product; directed graph -> inf).

## v55 — Structural slot rule for hadron masses, 2026-12-07
- particles/slot_predeclared.md (SHA 9bd748c6), slot.py, slot.json. Rule: mass = sum of slot energies, S = 313.85 MeV, S_s = S + 93.5.
- T1 nucleon 941.6 vs 938.9 (+0.3%) PASS; T2 strange baryons -7 to -27% FAIL; T3 Lambda=Sigma FAIL (77 MeV split);
  T4 Delta = N FAIL (-23.6%); T5 vector mesons ~-20% FAIL. Verdict FAILS.
- Diagnostic: the spin-averaged nonstrange baryon is 1134 MeV (378/slot), so 3 x 313.85 ~ proton matches the spin-lowered state,
  which weakens the coincidence. Strange step is ~150 MeV, not 93.5. Missing: a spin-alignment energy term.

## v56 — Gap pressure (bag) rule, 2026-12-07
- particles/bag_predeclared.md (SHA 6346cac5), bag.py/json. B, C fitted to N and Delta; m_s = 93.5 (PDG current), Z0 = 0.
- B^(1/4) = 111 MeV, R_N = 1.41 fm. H1 strange baryons -8 to -20% FAIL; H2 rho +17% FAIL; H3 sea pressure (hbar c/3.4 fm = 58 MeV) off by 1.92x FAIL.
- Post hoc (bag_posthoc.*): with m_s = 277 MeV (fitted to Omega, ~MIT 279) all baryons within 2%; mesons still +17%.
  Lesson: pressure + spin structure works for baryons, strange gap needs ~277 MeV; sea pressure scale ~2x too low in B^(1/4) (~14x in pressure), same missing-scale problem.

## v57 — 2D->3D translation cost (Bekenstein bits), 2026-12-07
- particles/translate_predeclared.md (SHA d3ee335a), translate.py/json. N = 2 pi M R/(hbar c ln2) with measured charge radii.
- Bits: p 36.2, pi+ 4.2, K+ 12.7, Sigma- 43.0. T1 equal bits/quark FAIL; T2 integers FAIL; T3 (12 bits/quark) pi +468%, K +89%, Sigma -16% FAIL.
- Post hoc: Sigma- radius error is large (r^2 = 0.61 +/- 0.21 fm^2); 36 bits needs r^2 = 0.43 (0.9 sigma), so both measured baryons
  are consistent with 36 = 3 x 12 bits. Mesons fail badly (pion is the special light Goldstone particle). Not evidence; noted for follow-up.

## v58 — 36-bit baryon rule registered as a forward prediction, 2026-12-07
- particles/baryon36_predeclared.md (SHA ee3841fc). R = 783.6 MeV fm / M for every ground-state baryon (charge radius; magnetic if neutral).
- Predictions: Lambda 0.702, Sigma+ 0.659, Xi- 0.593, Omega- 0.469, Lambda_c+ 0.343 fm. Pass window +/-10% in R.
- Non-blind check: neutron magnetic radius 0.864 vs 0.834 (-3.5%). Not evidence.

## v59 — Quarks as boundaries: fractional charge at pattern junctions, 2026-12-07
- particles/fraccharge_predeclared.md (SHA 55a3bec4), fraccharge.py/json, fraccharge_posthoc.*.
- D1 (1D period-3 chain, consistency): wall charges 0.3335 and 0.6667 PASS (Su-Schrieffer reproduced).
- D2a (PRIMARY, honeycomb gap network, Kekule three patterns, sharp Y junction): Q = 0 at half filling FAIL.
  Post hoc: 0 is forced by chiral symmetry; the junction's zero mode carries ~1/2 (0.37->0.45 rising with window), i.e. halves
  (Hou-Chamon-Mudry), not thirds.
- D2b (triangular balls, 3-sublattice potential, 1/3 filling): Q ~ 0 (0.09 -> -0.01) FAIL.
- Lesson: thirds arise on 1D boundaries (lines/strings), not at the 2D sea's three-way junctions.

## v60 — Quarks as string ends (1D creases joined at a Y), 2026-12-07
- particles/ystring_predeclared.md (SHA 41fa70fb), ystring.py/json, ystring_posthoc.*.
- Y1 each quark wall = -0.3333 (2/3 mod 1, a d-like quark) PASS. M1 meson walls -1/3 and +1/3, sum 0 PASS.
- Y2 junction charge -0.8335 (1/6 mod 1) FAIL. Post hoc: 1/6 mod 1 for all three ways of attaching the arms -> robust.
  Baryon total (3 quarks + junction) = -1.833, not a whole number. The junction itself is fractionally charged.

## v61 — One thread: baryon as one closed thread folded into three lobes, 2026-12-07
- particles/onethread_predeclared.md (SHA 99e9f2fd), onethread.py/json.
- C1 tip (quark) charges -0.3335, -0.3333, -0.3333 PASS. C2 centre charge +2.000 (0 mod 1) PASS. Total +1.000.
- Fixes v60's 1/6: no cut ends -> no fractional leftover. Consistency test (outcome forced by topology once walls are clean thirds).
- Centre's whole-number charge (+2, total +1) depends on cross-talk/mu details; not a proton prediction.

## v62 — Paper updated (strong-sector arc) + gap-spacing scale test, 2026-12-07
- Paper rev 53: new strong-sector paragraphs (Z3 seams/tesseract, quarks as gaps/boundaries/one thread, hadron-mass rules),
  failures list, 36-bit baryon prediction.
- particles/gapscale_predeclared.md (SHA 1224ee69), gapscale.json: strong scale from gap spacing l_g = 1.96 fm.
  sqrt(sigma) 4.4x, proton radius 0.43x, glueball 17x off -> FAILS (bag 1.44x pass, not independent). Not blind (disclosed).
  The sqrt(3) lead does not survive; fresh observables want lengths ~0.1-0.8 fm, far below the 2-3.4 fm lattice scales.

## v63 — Strong scale as a running-coupling (dynamical) scale: registered target, 2026-12-07
- particles/running_predeclared.md (SHA cf34d925), running.py/json. 2-loop QCD with thresholds from alpha_s(M_Z) = 0.1180.
- Required alpha_s^-1 at Planck mass 53.02 (52.96-53.08); at reduced Planck mass 51.21 (51.15-51.28). Lambda3 = 0.350 GeV (0.56 fm).
- Factor-2 window in the strong scale: alpha^-1 within about +/-1.1. A ~2% input fixes a 10^19 ratio.
- Numerology flag (not evidence; 8 tries, ~50% chance of a hit): 16 pi = 50.27 at the reduced Planck mass gives Lambda 1.8x.
- Target for any derivation of the sea's coupling: alpha_s^-1(M_red Planck) = 51.2 +/- 1.1.

## v64 — 16 pi numerology killed by precise data, 2026-12-07
- particles/sixteenpi_predeclared.md (SHA 07200138), sixteenpi.py/json.
- T1: alpha_s^-1 = 16 pi at the reduced Planck mass predicts alpha_s(M_Z) = 0.1334 vs 0.1180 +/- 0.0009 (17 sigma) FAIL.
- T2: one universal sea coupling for all forces: alpha_1^-1 75 vs 59, alpha_2^-1 31.2 vs 29.6 FAIL (expected).
- Target stands: alpha_s^-1(M_red Planck) = 51.21 (+/-0.06 from alpha_s(M_Z) error). Any sea derivation must hit it to ~0.1%.

## v65 — Why quarks exist: charge balance (anomaly cancellation) picks exactly three patterns, 2026-12-07
- particles/anomaly_predeclared.md (SHA 0205bba3), anomaly.py/json.
- A1: wall charges on period-q chains = -1/2, -1/3, -1/4, -1/5 (q = 2..5) PASS.
- A2: with N_c = q, quark charges -1/q and 1-1/q, leptons -1/0, all anomaly sums cancel ONLY for q = 3 PASS.
  q=2: SU2^2Y -1/2, Y^3 3/4, odd doublets; q=4: 1/2, -3/4, odd; q=5: 1, -3/2.
- Caveats: SM handedness is input; result was worked out by hand before hashing (consistency derivation, not blind).
  Meaning: a sea with three patterns is the only one whose boundary charges balance the electron.

## v66 — Handedness from the boundary (Haldane/Kaplan mechanism on the honeycomb), 2026-12-07
- particles/handed_predeclared.md (SHA 54c08235), handed.py/json, handed_h2fix.py/json.
- H1 Chern number +1 / -1 / +1 for twist +, twist -, twist + with offset: PASS (sign follows twist).
- H3 no twist: C = 0 PASS (no handedness without twist).
- H2 one-way edges: first scan FAIL from a measurement bug (both edge modes cross E=0 at the same k; sorted-index tracking
  mixed them). Fixed after seeing the result (disclosed): one mode per edge, opposite directions, reversed by the twist sign -> PASS.
- Done one dimension lower (2D bulk -> 1D edge); the full 4D -> 3D version is not done.

## v67 — Three generations as Z3 sectors, 2026-12-07
- particles/generations_predeclared.md (SHA d2f84823), generations.json. Not blind (disclosed).
- G1 exactly three light neutrinos: LEP 2.984 +/- 0.008 (2.0 sigma) PASS.
- G2 lepton mixing = Z3 Fourier (all 1/3): 5 of 9 within 0.10, max dev 0.35 (|U_e3|^2 = 0.022) FAIL.
- G3 quark mixing: 0 of 9; CKM nearly diagonal FAIL.
- Post hoc (known as 'trimaximal TM2'): the lepton middle column is ~1/3 each (0.30, 0.34, 0.36) -> a remnant Z3 pattern
  in neutrinos, broken in quarks. Simplest 'generations = Z3' fails; a broken-Z3 version stays open.

## v68 — Quark mixing from a stiff connected web (+ viewing-angle phases), 2026-12-07
- particles/web_predeclared.md (SHA 15906404), web.py/json. Nearest-neighbour web = Fritzsch texture (disclosed known failure).
- W1 real webs: best V_us 0.17/0.26, V_cb 0.076 (1.85x) FAIL. W2 two relative phases scanned: V_cb never below 0.076 FAIL.
- Meaning: viewing-angle distortion (phases) cannot lower V_cb; the web is too loose at its heavy (2-3) end.

## v69 — Hidden roots (garden picture): mixing from root depth, 2026-12-07
- particles/roots_predeclared.md (SHA e3f32d27), roots.json. Three variants declared up front.
- VA geometric 0.45/2.26/2.47 FAIL; VB down-set 0.99/3.44/8.22 FAIL; VC up-set 0.21/1.49/0.74 FAIL. Verdict FAILS.
- Ladder relation V_ub ~ V_us V_cb (any root model): 2.4x too big vs data.
- Post hoc lead (NOT evidence, chosen after seeing): first angle from the down roots, heavier angles from the up roots
  gives 0.99/1.49/0.74. Would need a reason (e.g. which roots sit in 'harder ground') registered before any new test.

## v70 — Why the sea cracks into quarks: stress kind (A) and binary-sea frustration (B), 2026-12-07
- particles/crackinfo_predeclared.md (SHA 3b25d64f), crackA.py/json, infoB.py/json.
- A: brittle triangular spring sheet. Three-way pull cracks first (a = 0.05 vs 0.07) but the lepton-like contraction
  also cracks (radial tension) and ends with as many broken bonds (38) -> FAIL. 'Even squeeze' only protects under
  squeeze from outside; a point contraction stretches its surroundings.
- B: triangular antiferromagnetic Ising (binary sea forced into a 3-way pattern), bonds frustrated = +2/3, satisfied = -1/3.
  Every triangle whole (B1 PASS, but true for any three such labels: trivial); single bonds thirds (B2 PASS).
  Triangles: 7192 sum 0 (udd-like), 8 sum +2 (uuu-like); +1 (uud, proton) is impossible for binary triangles.
  The opposite labelling gives +1 and -1 but never 0. A binary frustrated sea makes protons OR neutrons, not both.
- T->Y maturation deferred (needs an off-lattice crack model).

## v71 — Pressure (area) change around point loads: quick check, not pre-registered, 2026-12-07
- particles/dilation_check.py/json. Lepton-like point contraction: core area -1.07%, outside +0.045% (~24x smaller, finite-size).
  Three-way pull: no area change anywhere (core 8e-6), only shape distortion that spreads outward.
- Reading: uniform delta-p is self-contained (sealed, point-like: leptons); directional three-way distortion leaks into the
  surroundings and must be cancelled by partners (confinement). Hadron = extended low-pressure cavity (bag) held by its quarks.

## v72 — Pressure-pocket size rule registered against the 36-bit rule (opposite trends), 2026-12-07
- particles/pocket_predeclared.md (SHA 15375586). Pocket: R = 0.8409 fm (M/M_p)^(1/3) (heavier -> bigger).
  36-bit: R = 783.6/M (heavier -> smaller). Omega-: 1.020 vs 0.469 fm; Lambda_c+: 1.132 vs 0.343 fm.
- Sigma- now (non-blind): pocket 0.912 fm (+1.1 sigma in r^2), 36-bit 0.654 fm (-0.9 sigma): data cannot yet separate them.
- Disclosed lean: lattice QCD hints hyperons are more compact (favours 36-bit). Lepton side consistent (point-like).

## v73 — Hyperon sizes vs lattice QCD (secondary) + paper update, 2026-12-07
- particles/latticecheck.json. Lattice: Sigma+ 0.82 fm, Xi- 0.55 fm (Lin & Orginos 2009), Omega- 0.59 fm (Alexandrou et al. 2010);
  charmed baryons more compact than the proton (Can et al. 2014).
- Pocket rule (R ~ M^1/3): +11%, +71%, +73%, wrong direction -> FAILS. 36-bit rule (R ~ 1/M): -20%, +7%, -20%:
  right direction, too steep; not decisive (old lattice, heavy pions, large systematics).
- Paper rev 56: handedness, generations, mixing (web/roots), crack/information tests, hyperon sizes; failures list extended.

## v74 — Two boundaries / parity theorem / bonds as bits; birefringence status, 2026-12-07
- particles/twoboundary_predeclared.md (SHA d0f7dec2), twoboundary.py/json.
- TB1 (theorem, diagnostic): binary spins on balls fix the parity of quark counts per triangle; no two-layer combination
  (16 checked) gives both proton (+1) and neutron (0). PASS (prediction confirmed).
- TB2: with the bits on the BONDS (Z2 gauge sea), triangles give -1, 0, +1, +2 (ddd, udd, uud, uuu); p <-> n is exactly
  one flux flip with charge change 1 (shape of beta decay: the unit must leave as a lepton knot). PASS (near-trivial by counting).
- Reading: the sea's information must live in the relations (gaps/bonds) between balls, not in the balls.
- birefringence_status.json: model 0.209 deg vs ACT DR6 0.215+/-0.074 (0.1 sigma), ACT+Planck 0.277+/-0.057 (1.2 sigma),
  Planck 0.387+/-0.094 (1.9 sigma); all positive (sign matches). Not blind.

## v75 — Connection (bond) bits and gravity, 2026-12-07
- gravity/bondgravity_predeclared.md (SHA 4bf76147), bondgravity*.py/json.
- G1: physical bits in the bond sea = 2N+1 = one per gap (triangle) + global terms, exact on 3x3, 4x4, 6x6 tori. PASS.
- G2 area law: S = (boundary balls) - 1 bits, exact for every disk (R 1.5-4.5). Topological term: first Kitaev-Preskill run
  gave 4 bits from a region-definition bug (site-built regions are not unions of bond sets); fixed after seeing it (disclosed):
  gamma = 1 bit exactly at R = 3.5, 4.5, 5.5 -> PASS after disclosed fix.
- G3: one bit per boundary ball, the SAME density as the earlier ball-bit count -> 1/G = 4 eta unchanged, plus a fixed
  -1 bit (-ln 2) correction to horizon entropy (vs LQG's -(3/2) ln A). Quark/proton-neutron bits and gravity's bits are one set.

## v76 — Emergent U(1) field in the bond-bit sea (honeycomb dimer Coulomb phase), 2026-12-07
- particles/light_predeclared.md (SHA fd833468), light.py/json, light_posthoc.py/json. Worm Monte Carlo, L = 48.
- L1 field: dimer correlations fall as r^-1.92 (target 2.0 +/- 0.2) PASS -> conserved flux field with Coulomb-phase behaviour.
- L2 charges: defect-pair correlation r^-0.40 (target 0.5 +/- 0.1) FAIL. Post hoc L = 96: 0.42-0.45, moving toward 0.5
  (finite torus suspected) but still outside; the recalled exact value may also be imprecise. Power-law pairing seen either way.
- L3 limit: static field only; real propagating light needs quantum dynamics and a 3D bulk (2D compact U(1) confines).

## v77 — Literature positioning, 2026-12-07
- literature_positioning.md: Levin & Wen string-nets already derive photons, electrons, quarks from lattice bits; entanglement-gravity
  from qubits (incl. topological entropy, G from categorical data) is an active literature. Most gyre links reproduce known results.
  Candidate new content: birefringence alpha/2 = 0.209 deg from a full twist, and the single twist fixing weak handedness + beta sign.

## v78 — Birefringence derivation, assumptions and kill conditions, 2026-12-07
- birefringence_derivation.md: beta = alpha * Delta theta / (4 pi), Delta theta = 2 pi -> alpha/2 = 0.20905 deg (alpha(0)); not blind.
- Assumptions: A1 sector (an extra SU(2) turn would double it to 0.418 deg; NOT a fallback), A2 exactly one turn, A3 all after recombination.
- Kill conditions: value (once sigma <= 0.03 deg), sign, frequency dependence, anisotropy, time oscillation, reionisation vs
  recombination mismatch > 1%.
- Sign link to weak handedness via the electroweak anomaly: sign(beta) = handedness x matter; CP-mirror universe -> beta < 0.

## v79 — References verified, sign re-check, Zenodo package, 2026-12-07
- Paper references 3-8, 10 verified against source pages and linked. sign_recheck.md (SHA 8f6a56c1): F Ftilde/epsilon convention
  cancels (same helicity amplified early and slower late); Kamada-Long positive helicity confirmed; remaining: release assumption
  + one sky convention; confidence ~90%.
- ZENODO_README.md: upload instructions, verification, table of open predictions with hashes, disclosures.

## v80 — Light in 3D: Coulomb phase of the 3D ice-rule bit sea, 2026-12-07
- particles/light3d_predeclared.md (SHA 9a4b96a4), light3d.py/json. Diamond lattice (3D cousin of the honeycomb gap network),
  bond bits with the 2-in-2-out rule, worm sampling, L = 6 cells.
- D1: longitudinal/transverse field ratio ~ 1e-32 -> field exactly divergence-free (Maxwell-like, pinch point) PASS.
- D2: first fit used invalid distances (zero counts: same-type nodes sit every 4 units on the axis); refit after disclosure on
  r = 4, 8, 12: q = 0.08 (0.09 for r <= L/3) vs 2D sheet 0.40 -> charges essentially free in 3D. PASS after disclosed fix.
  Caveat: small torus; flatness partly finite-size.
- D3 (limit): propagating photons need quantum ring-exchange; the speed of light would be set by that rate (a missing dynamical number).

## v81 — Can sea counting fix the force strengths? 2026-12-07
- particles/couplings_predeclared.md (SHA 2f398a10), couplings.json. Literature: emergent alpha in quantum spin ice is ~10x QED and
  tunable (Pace et al. PRL 127, 117205, 2021) -> structure alone does not fix alpha.
- C1: with the sea's charge-count normalisation (5/3), inverse couplings at the reduced Planck mass are 34.3 / 48.7 / 50.6
  (spread 37%) FAIL (expected; SM does not unify).
- C2: weak and strong nearly meet (~1e17 GeV); only hypercharge is off; meeting at the sea scale would need k_Y = 2.41 (not 5/3).
- Conclusion: every remaining number (alpha, alpha_s, speed of light, masses) needs the sea's DYNAMICS (its microscopic rates),
  not more counting.

## v82 — Induced electromagnetism (field made entirely by the process), 2026-12-07 — non-blind check
- particles/induced_em.py/json. Bryce: EM has no origin of its own; it arises from the 2D->3D process / knots radiating.
  Physics name: induced (composite) gauge field (Zeldovich/Sakharov): alpha_Y^-1(sea scale) = 0, all stiffness from charged modes.
- With Standard Model charges only: alpha_Y^-1(M_Z) = 41.1 predicted vs 98.3 measured (field 2.4x too strong / too little stiffness).
- Needs extra charged modes worth b ~ 9.5 (vs SM 6.8) if they are light; more if heavy. Target for the bit-flip (dynamics) work.

## v83 — A knot forms: the bit sea's reaction field, 2026-12-07
- particles/knotfield_predeclared.md (SHA a2c51fe0), knotfield.py/json. 3D ice sea, L = 8; open bit string leaves +1/-1 charges.
- R1 Gauss law: net outward arrows = 2 through every shell r = 1..12 PASS (exact; the medium's reaction carries the knot's
  twist outward undiminished).
- R2 falloff: radial field ~ r^-1.58 over r = 3..10 (target 2.0 +/- 0.4) FAIL. Lattice shells at r = 3,4 are uneven
  (0.011, 0.045). Post hoc (not scored): r = 5..10 gives p = 2.16.
- R3 reaction coefficient (classical stiffness^-1) = 0.37 in arrow units; becomes alpha only with quantum flip dynamics.

## v84 — Bit flips -> light: incompressible sea carries only sideways waves, 2026-12-07
- particles/flips_predeclared.md (SHA bc64d7b8), flips.py/json. Diamond ice, hexagon ring flips (1024 rings, 6 per bond).
- F1 push-pull modes: zero frequency at every k (never travel) PASS. F2 exactly two travelling branches, omega/k constant
  (to 0.03%) PASS. F3 speed equal along [100]/[110]/[111] to 4e-5 PASS. F4 c = 4.0 sqrt(UK) in units of a/4 (= a sqrt(UK)).
- Counting reason: 4 bonds per primitive cell - 2 Gauss (incompressibility) constraints = 2 polarisations of light.
- Disclosed: linearised U(1) lattice gauge theory of quantum spin ice (Hermele-Fisher-Balents 2004); expected to pass.

## v85 — alpha from the sea's flip rate and stiffness, 2026-12-07
- particles/alpha_predeclared.md (SHA 65c2de5c), alpha.py/json. alpha = (kappa/16 pi) sqrt(U/K), kappa = 3.912 (lattice Green's fn).
- A1 'one read per flip' U = K: alpha = 0.0778 (1/12.8) vs sea-scale target 1/106 FAIL. Cross-check: matches the quantum spin ice
  literature value (~0.08, Pace et al. 2021) at its natural point.
- A2 needed: U/K = 0.0147 (K/U ~ 68) for 1/106 at the sea scale; U/K = 0.0088 (K/U ~ 114) for 1/137.
- Meaning: alpha is ONE dimensionless sea number; real electromagnetism needs flipping ~68x easier than holding strain.

## v86 — Lubricated (superfluid) sea: 2^6 idea for alpha, frictionless motion, 2026-12-07
- particles/lube_predeclared.md (SHA bca8b91e), lube.py/json. alpha = sqrt(U/K)/(4 pi) (kappa = 4 analytic; c = 4 sqrt(UK)).
- Target (2-loop + yt): alpha_em^-1 at reduced Planck = 105.19 (alpha_Y^-1 56.85 + alpha_2^-1 48.34).
- L1 'K/U = 2^6 = 64' -> 32 pi = 100.53, -4.4% (window 1%) FAIL. Needed K/U = 70.1 (or 20.4 if the sea's U(1) is hypercharge only).
- S1 Landau/superfluid: frictionless motion exists PASS; lattice minimum omega/k = 0.021 c only at Planck momenta; for p << Planck,
  no drag up to ~c (consistent with Newton's first law; Lorentz violation only at Planck scale).

## v87 — Which force is the sea's field? (mapping step), 2026-12-07
- particles/seamap.json. An ice-type sea gives an ABELIAN U(1): at the sea scale (before electroweak mixing) the only abelian
  force is hypercharge, and the sea's unit charge (one knot) = the electron's (right-handed) hypercharge -> k_Y = 1.
- Target: alpha_Y^-1 = 56.85 -> sqrt(K/U) = 4.52, K/U = 20.5 (not 70: the 105 target mixed in the weak force).
- POST HOC observation (not evidence): in these natural units the three sea-scale inverse couplings are 56.8 / 48.3 / 51.1,
  within +/-9% of each other (vs 37% spread in grand-unified 5/3 units).
- Next needs a microscopic rule for K/U from the 2D->3D 'read' process.

## v88 — 'One tick = one bit': time-as-entropy rules for K/U, 2026-12-07
- particles/tick_predeclared.md (SHA d9216f49), tick.py/json. Target K/U = 20.46 (hypercharge).
- R1 Pauling (rings per node / entropy bits per node) = 3.42 -> alpha^-1 23.2 FAIL.
- R2 rings read per flippable ring = 1/p_flip, p_flip = 0.1746 +/- 0.0003 -> 5.73 -> alpha^-1 30.1 FAIL.
- Both give a far too strong electromagnetism (alpha^-1 23-30 vs 56.8). Simple entropy counting does not supply K/U ~ 20.

## v89 — Time from the lightest neutrino (registered); coupling-target assumption, 2026-12-07
- nutime_predeclared.md (final SHA in list), forecast/nutime.json. m_lightest = rho_DE^(1/4) = 2.24 meV; sum 61.3 meV (NO) /
  101.4 meV (IO); masses scale as rho_DE(z)^(1/4) with the model's DE history (~0 by z ~ 6), so cosmology assuming constant masses
  should infer a lower sum than oscillations require (matches present tension; noticed after reading it; not blind).
- coupling_targets_assumption.md: every sea-scale target assumes no extinct/undiscovered heavy species up to the Planck scale.

## v90 — lock / frozen-zone test (2026-12-07), pre-declared lock_predeclared.md (9044515f)
Idea (Bryce): EM is the tension holding knots from untying, a time dilation local to the throat.
Sea: diamond ice 1728 nodes, 3456 rings; charge pair half a box apart; clock rate = ring-flip rate.
Z1 PASS: core ring rate ratio 0.752 (naive count 0.75). Z2 neither: no halo, deficits beyond core 0 +-0.5% (r=2.9-6.3).
Z3 FAIL: slowdown 1.33 (need >=10; proton would need ~1e65). L1 FAIL: lone charge survival 0.85 (<0.95) - small box,
partner found it. L2 PASS 0.55 but median step 0 (many re-annihilate on the first hop; weak). L3 PASS (code check).
Disclosed pre-result fix: first trial started from a frozen ordered ice state (far rate 0.003); added loop (worm) moves
to equilibrate. Rules unchanged. Reading: the field locks charge (conservation) but makes no extended frozen zone.

## v91 — belt / pull / rim test (2026-12-07), pre-declared belt_predeclared.md (e1dc58f2)
Picture (Bryce): knot = twistable diaphragm, throat in a swivel mount (medium), pull keeps it twisted and tight.
Model: tether of 30 frame segments (3D rotations), Kb=1, Kt=3, ends clamped, pull F on the far end.
B1 PASS: one unit (360 deg) never untied; long runs settle exactly at the topological floor 0.32779.
B2 FAIL as registered: 6000-step relaxations of two units (720 deg) reached 0.08-0.54, not < 0.039.
   Disclosed post-result fix (belt_fix.py): longer relaxation -> 8/8 two-unit twists untie completely (E -> 3e-7).
   So the belt rule (spin-1/2 behaviour) appears, but the registered test failed on run length.
P1 PASS: twist kept 0.14 at F=0 (slumps into coils); 1.00 for every F >= 0.05.
P2/P3 first run INVALID: the NEB path never untied (B2 trajectory too short).
   Rerun on a real untying path (belt_fix2.py, disclosed): barrier 0.77, 1.27, 1.467, 1.468, 1.469 at F=0.5,1,2,3,4.
   P2 formally PASS (rises each step) but flat above F=2: the rim is a small local slip, not set by the pull.
P3 FAIL: barrier/Kt <= 0.49 -> lifetime exponent ~10 (with K/U = 20.46), need ~150. A found path bounds the true rim
   from above, so the real rim is no higher. One-unit twists are locked absolutely (topology) - this protects
   "fermion-ness" (odd/even), not proton number.

## v92 — friction-lock (grip) test (2026-12-07), pre-declared grip_predeclared.md (9ae0ed7e)
Idea (Bryce): EM locks knots the way friction does (leverage from pressing, the hold-against-a-wall demo).
Model: bead strand wrapped on a bead post, pure r^-12 repulsion only (no friction put in), quasi-static load ramp (x1.04).
Commensurate mu = 0.017 (R^2 0.80); ratio at pi = 1.08. Q1 FAIL, Q2 FAIL (no clean capstan), Q3 PASS (ratio load-independent,
but at the step resolution), Q4 PASS (incommensurate mu 0.008, also near resolution), Q5 FAIL: 1400 wraps needed for e^150.
Post-hoc (not registered, grip_posthoc.py, finer x1.01 steps): pressing harder makes it SLICKER: ratio 1.12-1.27 at
T_hold=1, 1.02-1.03 at 30, 1.00 at 100. Smooth repulsive contact is near-superlubric; no self-locking emerges.
Reading: in a lubricated light-like medium, friction cannot be the lock; any lock must be geometric/topological interlock.

## v93 — Reduce / Expel / Cancel locks (2026-12-07), pre-declared trio_predeclared.md (1ca58f59)
A Reduce (ice sea, frozen region, exact chain-rule entropy cost, kT):
  ball r=1.5/2.5/3.5 (coordinate units): 4/16/40 bonds cost 1.15/6.59/17.89 (rising).
  tube (along x, r 1.5) L=4/8/12: 4/8/12 bonds cost 1.47/5.36/5.36 - last 4 bonds forced by the ice rule (3 of 4 bonds at a node
  frozen fixes the 4th; checked in dbgA.py, not a bug), so not strictly rising -> A1 FAIL. Tube geometry was sparse (disclosed).
  A2 shape-dependent (per-bond 0.29-0.67, spread 0.87). A3 FAIL: 17.9 kT vs 150. Equal-bond (12) tube 5.36 vs ball 5.37: no Boyer sign seen.
B Expel (ice with charges, J_in 0.5 ball r 7, J_out 6, +2 pinned at centre): Q_enc(3-5) = 0.21 -> B1 PASS (screened).
  Q_enc(8.5-10) = 0.14 -> B2 FAIL: no surface layer; the partner charge stayed inside the ball (acts like a grounded
  conductor: field hidden completely, nothing reappears outside). Control Q_enc(3-5) = 1.91 -> B3 PASS.
C Cancel (Z3 gauge, 12^3): chi(3,3) = 0.515 (b 0.7), 0.241 (b 1.0), ~1e-6 (b 1.5) -> C1 PASS, C2 PASS.
  C3 (stated): the ice/U(1) sea is in the no-lock (deconfined) phase for its own charges.
Reading: only cancellation gives a cost that keeps rising with distance (a true lock), and only in a confining phase;
it locks quarks inside, not the proton as a whole. Squeeze is real but small (~0.45 kT per frozen bond).

## v94 — gap bubble test (2026-12-07), pre-declared bubble_predeclared.md (9d9e601f)
Idea (Bryce): quark-gaps alter the phase of the sea around them; quarks are glints of something bigger.
Z3 sea; no hysteresis seen (transition looks continuous or very weak), beta_c = 1.075 from steepest jump; bulk 1.125 (free).
Plaquette midpoint 0.848 (locked 0.725, free 0.971). sigma(beta_c-0.05) = 0.238.
1 gap: R = 0 (dip to 0.90 only at r~1.25). 3 gaps (triangle side 2): R = 1.25; core plaquette 0.60 (deeper than the
locked phase), 0.80 at 1.25, recovering by ~3. T1 FAIL (R < 2), T2 PASS (3 gaps > 1 gap), T3 not scored.
Unscored note: R*sqrt(sigma) = 1.25*0.488 = 0.61 vs 1.87 target.
Reading: gaps cooperate - three together create a small locked pocket that one gap cannot - but it does not spread into a
proton-sized bubble in this sea. The pocket is about a third of the size needed.

## v95 — global gap background (2026-12-07), pre-declared background_predeclared.md (df7291a7)
Z3 sea, random gaps at density f; strong beta 1.125, EM-like beta 1.257 (x57/51). Creutz chi(2,2) strong / EM-like:
f=0: 0.004/0.0005; 0.02: 0.084/0.021; 0.05: 0.20/0.093; 0.10: 0.33/0.19; 0.15: 0.45/0.33; 0.20: 0.49/0.40.
G1 PASS: 2% gaps lock the strong sea globally. G2 FAIL, G3 FAIL: the EM-like sea locks too (0.021 > 0.01 at f=0.02).
Possible narrow window below f=0.02 was not tested (not scored). Reading: a thin universal gap background does lock the
sea everywhere, but stiffness alone (11% apart at Planck) cannot keep EM free; the split must come from the kind of
sea (non-abelian vs abelian), as in standard physics.

## v96 — kind of sea (SU(2) vs U(1), 4D 8^4) with gap background (2026-12-07), pre-declared kind_predeclared.md (33108dc0)
chi(2,2) SU(2) beta 2.3 / U(1) beta 1.1: f=0 0.32/0.11; 0.02 0.40/0.15; 0.05 0.51/0.37; 0.10 0.66/0.59.
N1 FAIL (U(1) 0.11 > 0.01), N2 FAIL, N3 PASS (SU(2) locked at all f). Window: none.
Why N1 failed: at beta 1.1 the U(1) Coulomb force is strong, and a 2x2 Creutz ratio picks it up; the 0.01 threshold was a
poor diagnostic (my error in the registration). Post-hoc (not registered, kind_posthoc.py): chi(3,3)/chi(2,2):
SU(2) f=0 0.71 (flat: lock); U(1) f=0 0.51 (falling: Coulomb-like); U(1) f=0.05 0.83, plaquette 0.511 (locked phase).
Reading: suggestive that the kind of sea matters at f=0, but at the fragile coupling chosen, a few % gaps lock EM too.
Real EM is far stiffer (beta = alpha^-1/(4pi) ~ 8.4 at the reduced Planck scale, vs 1.1 here): untested.

## v97 — EM at real stiffness (beta 8.37) with gaps (2026-12-07), pre-declared stiffem_predeclared.md (87960507)
chi(3,3) cold / hot (plaquette): f=0 0.003/0.016 (0.97); 0.02 0.004/0.058 (0.90); 0.05 0.005/0.087 (0.80);
0.10 0.015/0.163 (0.63); 0.20 0.081/0.514 (0.38); 0.30 0.250/0.571 (0.21).
Registered: E1 FAIL, E2 FAIL (hot starts exceed 0.02), E3 lowest lock f = 0.02.
Post-hoc (not registered): hot starts run 10x longer still give chi33 = 0.027 with NO gaps (stiff U(1) is certainly free
there), so hot starts are trapped in frozen flux / monopole states the Metropolis update can't remove. Cold and hot agree on
plaquettes but not long loops. Test is INCONCLUSIVE as an equilibrium measurement; registered fails stand.
Cold-only reading (not scored): EM free up to 10% gaps, locks at 20%; the v95 strong-locking density was 2%.
Needs a better updater (overrelaxation / monopole moves) to settle.

## v98 — EM real stiffness, retry with overrelaxation + annealed hot start (2026-12-07), pre-declared stiffem2_predeclared.md (e311c35b)
chi(3,3) cold / hot (plaquette): f=0 0.0029/0.0029 (0.97); 0.02 0.0035/0.0434 (0.90); 0.05 0.0042/0.0048 (0.80);
0.10 0.0152/0.0160 (0.64); 0.20 0.061/0.079 (0.38).
V0 PASS (updater now passes the no-gap control). E1 FAIL (one hot run at 2% = 0.043). E2 FAIL (same run). E3 = 0.02.
Post-hoc (not registered): the 2% hot run is non-monotonic (5% and 10% free in both starts). Reruns with new seeds:
0.0037 (free) and 0.022 (borderline). So hot starts at 2% sometimes trap. Registered fails stand.
Reading (not scored): 9 of 10 registered runs say EM is free up to 10% gaps and locks by 20%; strong sea locked at 2%.
Leaning toward a real window, not settled.

## v99 — honing the EM window (2026-12-07), pre-declared hone_predeclared.md (b032c09d)
Shape rule (chosen after seeing v98, disclosed): FREE if chi33/chi22 <= 0.5, LOCKED if >= 0.7 and chi33 >= 0.01.
4 fresh runs per f (2 cold, 2 annealed hot). 0.02 4/4 free; 0.05 3/4 free; 0.06 4/4 free; 0.07-0.09 mixed (crossover);
0.10 4/4 locked. H1 PASS (2% free, v98 outlier settled), H2 PASS, H3 f_EM = 0.08 (last free 0.06, first locked 0.10).
Isolated hot runs with ratio > 1 and chi22 > 0.02 (0.05, 0.07, 0.09) match the trapped-flux signature.
Reading: with real EM stiffness, a shared gap background below ~6-8% leaves EM free, while the self-interacting
strong stand-in is locked at every density (v96) and the Z3 sea locked everywhere from 2% (v95). Window exists.

## v100 — what gap density does the model give? (2026-12-07), pre-declared gapdensity_predeclared.md (6cbcf427)
R1 2D packing voids 1-pi/(2 sqrt3) = 0.0931: crossover band; check runs 3/4 LOCKED -> would lock EM.
R1b 3D packing voids 0.2595: locks EM.
R2 coupling softening (1-f)^4 = 51.09/56.85 -> f = 0.0264: IN WINDOW; check runs 4/4 FREE. With SU(2) 48.34/56.85: 0.0397.
Assumption of R2: gaps soften only the colour sea and the seas would be equally stiff without gaps (disclosed; differs
from the shared-background assumption of v95-v99). Three rules tried. R2 = 2.6% is also just above the 2% at which
the Z3 sea locked globally (v95): a window of about 2-6% where all pieces fit.

## v101 — reconciling gap assumptions (2026-12-07), pre-declared reconcile_predeclared.md (4f56e2f0)
C1 colour-only gaps: f = 2.6%, consistent, EM untouched by construction (needs a reason).
C2 charge-weighted sharing (s = 11/12 from quark Y^2 vs colour weights): f = 24.5%, EM effective 22.5% -> locks EM. FAIL.
C3 GUT normalisation (k_Y = 5/3): alpha1^-1 = 34.11 < 51.09 -> no positive f; R2 depends on the k_Y = 1 choice.
Reading: the v100 2.6% survives only if (a) gaps act on the colour sea alone and (b) hypercharge uses k_Y = 1.
Both are now explicit, load-bearing assumptions. The result is weaker than v100 suggested.

## v102 — the gyre's own EM sea (diamond ice) with 2.6% gaps (2026-12-07), pre-declared dilute_predeclared.md (6957c059)
Q_enc(3-5) of a pinned +2: f=0 1.88; 0.01 2.00; 0.026 2.20; 0.05 1.18. Orphan (3-bond) nodes: 54 / 168 / 278.
V1 PASS, V2 PASS (2.6% gaps do not screen the field). My stated expectation (fail) was wrong.
Post-hoc (not registered), 3 vacancy layouts each: f=0.026 -> 2.35, 2.00, 1.35 (all >= 1.2); f=0.05 -> 0.85, 0.93, 3.37.
Orphan charges are partly frozen (mean |<Q>| ~0.36 of max). They act as random background charges, not a screening
plasma: at 2.6% the test charge's field still dominates nearby; by 5% random orphan charges swamp it.
Reading: the model's own EM sea tolerates the 2.6% gap density (unlike the textbook stand-in's fragility), with a
caveat: gaps seed weak random background charges in the EM sea.

## v103 — Kibble-Zurek knot count (2026-12-07), pre-declared kz_predeclared.md (8fb2b7d3)
Part 1 (3D XY, 32^3, Metropolis): registered count at t_c + t_hat: 0.134 -> 0.143 as tau_Q 64 -> 2048, kappa = -0.02
(KZ 0.573). K1 FAIL. Cause: still near T_c, thermal vortices dominate the count (protocol flaw, mine).
Post-hoc (not registered): instant cool (T=0.05, 30 sweeps) before counting: density 0.0168 -> 0.0085, kappa = 0.17, R^2 0.90.
Trapped knots do decrease with slower cooling, but far more weakly than KZ on this small lattice. Not KZ-confirmed.
Part 2 (arithmetic): flash at reduced Planck T: tau_Q/tau_0 = T/H = 0.30 < 1 -> no adiabatic stage; about one knot per
correlation volume -> ~4.1 knots per photon. K2: OVERPRODUCES (vs baryons per photon 6.1e-10).
Net bias needed if matter = knot excess: eps = 1.5e-10. Reframe: at a Planck flash the issue is too many knots plus an
unknown annihilation efficiency and a tiny bias, not too few knots.

## v104 — cancelling efficiency and the bias (2026-12-07), pre-declared bias_predeclared.md (f77abcc3)
A PASS: knots cancelling like baryons freeze out at x_f = 42; symmetric leftover 5.8e-19 per photon << 6.1e-10.
  Cancelling efficiency is not the problem.
B FAIL: required bias 1.5e-10; twist estimate (alpha/2)/g* = 3.4e-5, 2.3e5 times too large.
  Target for the model: an extra dilution of ~2.3e5 (or a bias mechanism that much weaker).
Note: net excess is conserved by pair cancelling, so the matter question is now purely the bias size.

## v105 — can the medium's settling dilute the bias by 2.3e5? (2026-12-07), pre-declared dilution_predeclared.md (8c104d22)
E1 late knot cancelling heats: r = 11.9 -> D ~ 6.4. FAIL. E2 flash latent heat, no supercooling: D ~ 1.7. FAIL.
E3 Planck-mass knots settling at gravitational rate: D ~ 1. FAIL.
Targets a mechanism must hit: supercooling by x61 (T_c/T_conversion), OR Planck-mass knots living ~1.3e11 Planck times
(release at T ~ 8e12 GeV). Neither follows from anything yet in the model.
Reading: the known mechanism is possible in principle but none of the model's natural versions supplies it; the twist bias
stays ~2e5 too large unless a long-lived heavy-knot stage or strong supercooling is added.

## v106 — matter from hypercharge helicity (chiral anomaly) (2026-12-07), pre-declared helicity_predeclared.md (6b83c390)
H1 sign: consistent, but by construction (birefringence_derivation W1-W3 already used Kamada-Long's "positive helicity ->
   matter"). Literature conflict: Fujita-Kamada 2016 v1 abstract says "negative helicity"; unresolved here.
H2 size with one turn per Hubble time at the EW epoch: xi = 0.0102 (no growth), h/s = 1.0e-20, n_B/s = 2.5e-23 vs 8.7e-11
   (3e-13 of needed). FAIL.
H3 tachyonic growth (xi >= 1) needs theta_dot/H >= 616, i.e. ~98 turns per Hubble time (= 1/alpha_Y, by construction).
Reading: the mechanism needs a FAST early twist (~100 turns per Hubble time); the model's single slow turn makes ~1e-13 of
the matter. A fast early "tying" spin is a new requirement, not something the model has yet.

## v107 — ice-skater spin-down with/without EM braking (2026-12-07), pre-declared spindown_predeclared.md (f685fc24)
Normalised to one turn after recombination: theta_dot/H at recombination = 8.9.
S1 YES: no braking -> theta_dot/H at EW = 3.4e13, overshoot x5.6e10 over the 616 needed.
S2 YES: thermal brake Gamma = alpha_Y^2 T has Gamma/H = 7.4e11 at EW -> erases any spin (and the late turn).
S3 pure spin-down: reionisation/recombination rotation = 7.2e-4 (beta_reion ~ 0.00015 deg) vs registered K6 0.999.
Conclusion (as pre-stated): neither natural law gives "just right"; a braking law is a required model input.
New distinguishing observable: if the twist is still spinning down, large-angle (reionisation) CMB polarisation shows
almost no rotation while small-angle shows 0.21 deg; the registered steady-twist prediction says both 0.21 deg.

## v108 — boundary-anchored twisted vortex forest (2026-12-07), pre-declared vortexforest_predeclared.md (c32eb434)
V1 PASS (near-automatic): vortex core spin / H at EW = 7e15 (need 616).
V2 FAIL: matter as net vortex excess = bulk rotation; 1.5e-10 at the flash grows to omega/H ~ 2e16 today vs CMB limit 5.2e-11.
   Any net circulation large enough for matter is excluded by the CMB by ~27 orders.
V3 FAIL: matter as helicity of twisted lines with zero net circulation needs w = 1.4e-9 turns per correlation length;
   with w ~ a* xi/R_f (xi/R_f = 3.4 at a Planck flash) the parent spin must be a* ~ 4e-10, far below astrophysical 0.01-1.
Reading: the forest solves the local-spin problem and keeps the universe non-rotating only if matter comes from twist
(helicity), not net circulation; but then the parent hole must be almost non-spinning (a* ~ 4e-10) or the twist diluted ~1e9.
Same pattern again: natural twist sources are far too strong.

## v109 — barrier suppression between twist and matter (2026-12-07), pre-declared suppress_predeclared.md (1211a736)
All six combinations FAIL (look-elsewhere: six tries). Closest: per-knot twist (3.42e-5) x knot rim (B = 10.0 from v91)
-> 1.5e-9, 10x too much (needs B = 12.3). Parent spin x rim: 1.2e4x too much (needs B = 19.4).
Electroweak / hypercharge instanton barriers (372, 714) suppress everything to nothing.
Reading: the knot rim from v91 is the right kind and nearly the right size of suppression (exponent 10 vs 12.3 needed);
a 23% higher rim would close it, but that would be tuning; not claimed.

## v110 — what would make the knot rim work? (2026-12-07), pre-declared rim_predeclared.md (962f8cfe)
barrier/Kt = 0.4888 at Kt/Kb = 3, 2, 1.5, 1, 0.8, 2/3 (identical): bending stiffness / Poisson ratio does not matter.
R1 PASS (reproduces v91). R2: no ratio reaches the needed 0.603. R3 FAIL: incompressible medium gives B = 10.0 (need 12.3).
Post-hoc (not registered): the barrier is a single-joint twist phase slip; its height depends on N, the number of links
sharing the 720-deg twist (analytic 1 + (N-1) sin^2(3pi/(2(N-1))) - N sin^2(2pi/N), x1.06 measured).
NEB checks: N = 40 -> 0.611 -> B = 12.5 -> bias 1.26e-10 (needed 1.5e-10); N = 50 -> 0.844 (less converged).
Reading: the dial is how far a knot's twist spreads in medium grains (~38-41 grains), not the medium's elasticity type.
Numerology warning: 2K/U = 40.9 sits in that range; not claimed. A rule for N must be pre-registered before use.

## v111 — do knots breathe, and how wide? (2026-12-07), pre-declared breather_predeclared.md (bb08196c)
Discrete sine-Gordon chain, K/U = 20.46 (kink length 4.52 grains), kink-antikink pair at rest, d0 = 1, 2, 4 kink lengths.
d0 = 1: 95% radiated away (kept 5%). d0 = 2 and 4: long-lived breathers (kept 91% and 99%), twist swinging through full
turns at the centre, 90%-energy width 26 and 25 grains (nearly the same: width IS selected by the medium).
B1 FAIL (the tight start did not survive), B2 FAIL (width ~25, not 34-46). My stated expectation (10-25) held.
Unscored follow-through: if the knot's twist spreads over ~25 grains, the v110 rim gives barrier/Kt ~0.40, B ~ 8.2,
bias ~9.6e-9 (~64x too much). Breathing gives a natural knot size, but not the size the matter amount needs.

## v112 — widening the knot: 3D, bound 720 deg, expansion (2026-12-07), pre-declared widen_predeclared.md (800fcfc2)
E1 3D breathing twist (oscillon): did not survive in any start (kept 0.07-2%). FAIL. A plain 3D twist breather is not
   self-sustaining here; a 3D knot would need topological structure, not just breathing.
E2 bound 720 deg (two twists + two anti-twists): gap 2l -> long-lived (81%), width 43 grains (in range);
   gap 4l -> radiated away. FAIL as registered (rule required all starts).
E3 expansion: widths 21 (H 0.05) and 17 (H 0.2): expansion NARROWS the knot. FAIL, as predicted.
Post-hoc (not registered, 15 starts): 8 formed long-lived lumps in two families: ~23-26 grains (6) and 43-44 grains (2,
both at inner gap 2l). The wide family is a genuine bound double breather, but not the generic outcome.
Follow-through (unscored): 43-44 grains -> rim B = 13.3-13.5 -> bias 4.8-5.7e-11 (about 3x too little);
25 grains -> 64x too much. The needed ~40 sits between the medium's two natural knot sizes.
Reading: the medium naturally supports two knot sizes, one per twist count; the two-twist (720 deg) state lands within
a factor ~3 of the matter amount. Next: whether 720-deg knots naturally settle in the wide state (formation statistics).

## v113 — one model, one barrier, with knot-induced stretch (2026-12-07), pre-declared onemodel_predeclared.md (74515f9a)
DISCLOSED NORMALISATION ERROR (found before this run): K in K/U is the cos coefficient; the v91 tether's equivalent is Kt/2.
v91 P3 and v109 used Kt -> their exponents were half the consistent value (rim B = 20.0, not 10.0). The v109 "10x" near-hit
and the v110-v112 "~40 grains" target rested on this factor of 2 and are superseded.
Single model (compact discrete sine-Gordon, K/U = 20.46, 720-deg knot, phase-slip barrier, no stitching):
c = 0 (no stretch): B = 17.8 -> bias 6.2e-13 (~240x too little). O1 FAIL (window 11.3-13.3), as predicted.
c = +1 (knot stretches the medium, compliance 1/K): B = 10.5 -> bias 9.1e-10 (~6x too much).
c = -1 (knot packs grains in): B = 24.7 -> bias 6e-16.
Reading: Bryce's "knots stretch the medium" moves the rim the right way by the right order (-7.3 in exponent) and the target
lies between no-stretch and natural-compliance stretch (would need c ~ 0.75: not claimed, that is tuning). Matter amount is
now bracketed within one model: 240x too little (rigid) to 6x too much (fully responsive).

## v114 — gravity fold (optical index) with the model's own G (2026-12-07), pre-declared fold_predeclared.md (43f81899)
Without fold: B = 17.8 (reproduces v113). With fold: the first solve gives Phi_min = -2.35 at the knot (strong field, far
outside the weak-field formula); the fold hits its cap (a = 3), the medium softens, and the knot UNTIES outright
(two 2-pi slips, energy -> 0). The reported B = 52.5 values belong to the already-untied state: not meaningful.
G1 FAIL. G2 (crease) not meaningful for the same reason.
Reading: a Planck-energy knot on ~2-Planck-length grains is inside its own gravitational radius; the fold is not subtle
at the flash, it is overwhelming, and knots would not survive. Rough, unscored: the fold reaches the "right" size
(comparable to the c ~ 0.75 stretch) only if knots form near T ~ 1e17 GeV (fold scales with T/M_P). Not claimed.

## v115 — the full chain: knots set when they survive their own fold (2026-12-07), pre-declared chain_predeclared.md (13dbac38)
T_set = 3.9e17 GeV (s = 0.164); fold a_max 2.3 at the edge; B_set = 8.63; bias 6.1e-9; tau_Q/tau_0 = 1.8 -> 2.47 knots/photon;
eta_pred = 1.5e-8 vs 6.1e-10 -> 25x too much. FAIL, as predicted (low rim at the survival edge).
Unscored scan: B rises as the universe cools: 9.6 (3.1e17), 10.8 (2.4e17), 12.4 (1.6e17), 14.7 (7.9e16), ... 17.7 (3.9e15 GeV).
B = 12.3 is reached at T ~ 1.6e17 GeV, i.e. ~0.4 T_set.
Caveat found: the conversion rule bias x e^-B is static. Dynamically, untying stays active only while T e^-B > H; with
T/H ~ 7 at these temperatures that needs B < ~2, so at B ~ 9 conversion is already frozen. The conversion step needs a real
dynamical model (rate equation through cooling) before the chain can be trusted. Next session.

## v116 — which helicity makes matter? convention-free derivation (2026-12-07), sign_anomaly.md
From A.B, E.B (convention-free), the physical chiral anomaly (E.B > 0 pumps right-handed states) and SM hypercharges:
dB/dt = - N_g g'^2/(16 pi^2) dh/dt -> a DECAYING POSITIVE helicity makes matter. Matches Kamada-Long Eq. (1.2).
Fujita-Kamada's "negative" traced to their eta_B ~ +dh/dt (opposite anomaly-coefficient sign convention; their footnote 6).
W1 holds; birefringence sign chain unchanged (remaining: S3 model assumption, S5 sky convention). Not a test (no outcome
to fit); recorded as a derivation with hash.

## v117 — rate equation through the cooling (2026-12-07), pre-declared rate_predeclared.md (ee8f638b)
Registered: P = 0.73 (I = 1.32), eta = 6.2e-5, ~1e5x too much. R1 FAIL.
Cause (a flaw in my registration, disclosed): holding B = 17.8 constant at low T means the barrier ENERGY shrank with the
temperature (treating the medium's energies as scaling with T forever), so untying attempts piled up as H fell.
Post-hoc (not registered): once knots set, the medium's stiffness is fixed, so B = E_b/T grows as it cools:
 barrier energy fixed at its set value (8.63 T_set): P = 3.8e-5, eta = 3.2e-9 (5.2x too much);
 barrier relaxed to the rigid value (17.8 T_set): eta = 1.6e-13 (4e3x too little).
Reading: with proper freeze-out the chain lands between ~5x too much and ~4000x too little, depending on how fast a knot's
fold relaxes after it sets. That relaxation speed is the next quantity to compute (not choose).

## v118 — Stage 1: does the fold relax after setting? (2026-12-07), pre-declared stage1_predeclared.md (f16ea8de)
D1: the fold's source (the knot's own energy) is fixed once the medium's constants are fixed -> the fold stays.
Fixed-fold branch applies: eta = 3.2e-9, 5.2x too much. S1 FAIL (window x3).
S2: fold light-crossing time 52 t_P vs Hubble time 56 t_P at T_set (ratio 0.93): the fold barely has time to form
when knots set. Knots slightly hotter than T_set may survive because their crushing fold cannot form in time, which would
move T_set (and eta). Flagged for Stage 2 (one dynamic simulation with light-speed fold response).
State of the matter chain: 5x too much on the self-consistent branch, with a timing correction of unknown sign pending.

## v119 — Stage 2a: fold forms at light speed (2026-12-07), pre-declared stage2a_predeclared.md (05141d53)
Rim vs fold fraction at s_set: f = 0 / 0.25 / 0.5 / 0.75 / 1 -> B = 17.83 / 14.04 / 11.51 / 9.91 / 8.63.
Fold grows linearly over the full light-crossing time (52 t_P) while T cools: eta = 2.1e-11 (29x too LITTLE). S1 FAIL.
Post-hoc sensitivity (not registered) to the growth time: 52 t_P -> 0.035x; 26 -> 0.32x; 13 -> 1.16x; instant -> 5.2x.
Reading: the matter amount now sits inside the range spanned by the model's own fold-timing uncertainty (0.035x to 5.2x);
the observed value corresponds to a growth time ~13-20 t_P (roughly the light crossing of the knot's core rather than its
whole extent). Not claimed: the actual growth law must come from a dynamic simulation (Stage 2 proper).

## v120 — Stage 2: the fold grows by itself (retarded gravity) (2026-12-07), pre-declared stage2_predeclared.md (bf1f7dea)
B(t) at t = 0,4,8,12,16,24,32+ t_P: 15.07, 13.85, 10.21, 9.00, 8.83, 8.79, 8.78 (fold half-formed by ~6 t_P: the core's
own and nearby energy dominates the 1/r sum). eta = 6.07e-10 vs 6.1e-10 observed (ratio 0.995). S1 PASS.
Note: at t = 0 the declared rule includes each grain's own energy (distance 0 <= c t), so the fold starts partly formed.
Quick robustness (not registered): attempt rate x0.3 -> 0.30x, x3 -> 2.99x; 4.1 knots/photon -> 1.66x; no self-gravity term
-> 0.69x. All within ~x3.
CAVEATS (essential): the chain was assembled over v103-v119 with the target known, including two corrections of my own
errors; the exact 0.995 is coincidental precision; untested inputs (K/U hypercharge normalisation, twist-bias rule,
grain = 2 l_P, 1D knot for a 3D object, bias x untying-fraction conversion) each carry factors of several or more.
Status: the first registered pass for the matter amount from the model's own pieces; NOT yet a robust prediction.
Stage 3 (full input variation) and Stage 4 (relics, proton stability, a second prediction) are required.

## v121 — Stage 3 sweep: FAIL, and a bug that RETRACTS the v120 pass (2026-12-07), pre-declared stage3_predeclared.md (aab9c7b6)
Registered sweep (a FAIL, b FAIL): every variation gave eta ~ 4.5e-5 to 2.0e-4 (7e4x to 3e5x too much), including the
baseline, which did NOT reproduce v120.
Cause found (dbg5/dbg6): the two kinks of the 720-deg knot repel and relax outward to links ~66 and ~133. v115-v120
searched slip links only in 70-130 (fold.py window), so the kink cores were never tested; the barriers reported came from
the kinks' flanks, partly along discontinuous constrained paths. With the whole chain searched (correct115):
 B at s_set = 0.002 (the knot is at the edge of untying, as expected at a survival edge), B(s/s_set = 0.8, 0.6, 0.4, 0.2,
 0.1) = 1.8, 4.4, 7.9, 12.4, 15.0; retarded B(t) = 8.2, 0.45, 0.13, 0.09, 0.08 ... -> eta = 8.4e-5 (1.4e5x too much).
RETRACTED: v115 B_set and scan, v117 diagnostics, v118, v119, v120 (including its registered PASS). v113 (global search)
and v114's qualitative result stand. Also: the "720-deg knot" in this chain is not a bound object (its two twists separate).
State: in this chain, knots set fragile, nearly all untie, and the twist bias gives ~1e5x too much matter. The matter
problem is back to "bias far too strong" for this route.

## v122 — moving breathing knot keeps a relativistic clock (de Broglie's precondition) (2026-12-08), pre-declared debroglie_predeclared.md (d575466c)
Sine-Gordon chain, K/U = 20.46, breather omega = 0.9, boosted to v/c = 0.3, 0.6 (c = medium wave speed = sqrt(K)).
D1 PASS: T_rest = 6.9826 vs 2pi/0.9 = 6.9813 (0.02%). D2 PASS: T_lab/T_rest = 1.0483 vs gamma 1.0480 (v/c 0.2993);
1.2485 vs 1.2459 (v/c 0.5965) -> deviations 0.02% and 0.2%.
Reading: knots in the grainy medium carry an internal clock that slows exactly as relativity requires, so a moving knot's
clock phase spread across space is a de Broglie wave (lambda = h/p with h set by the knot's frequency). Expected from the
continuum model's Lorentz invariance; the test shows the grains preserve it. Does NOT test interference or Bell.

## v123 — double slit for a breathing knot (2026-12-08), pre-declared slits_predeclared.md (fd64b23a)
2D oscillon (omega = 0.768), v = 0.6c, lambda_dB = 49.3 grains, predicted fringe spacing S = 97.9 grains; 24 runs.
I1: 0/24 runs produced a surviving lump beyond the slits (the knot broke up every time).
I2 FAIL (no landings to histogram). I3 registered PASS (4 screen peaks, mean spacing 74, within 30% of 97.9) BUT:
 contrast is shallow (~15%), there is a central MINIMUM at y = 160 (two-slit interference needs a central maximum), and the
 unregistered control (each slit alone, summed) reproduces the shape (correlation 0.92). The I3 pass is a false positive of
 the peak-spacing rule: the pattern is the two slits' separate shadows, not interference.
Reading: in this classical medium a breathing knot does not show wave-particle duality: at slits it breaks up rather than
arriving whole, and its field shows no interference fringes. The relativistic clock (v122) is present, but the quantum
part (single whole arrivals distributed by an interference pattern) does not emerge from the classical medium alone;
it would have to come from elsewhere in the model (e.g. the 2D information layer).

## v124 — 2D layer as a guiding wave: do knot odds relax to the Born rule? (2026-12-08), pre-declared born_predeclared.md (bce81f5a)
16-mode wave in a square (the 2D layer), 40,000 knots started UNIFORM, steered by v = grad(phase) (guidance law assumed).
Coarse-grained H vs |psi|^2: 0.764 -> 0.153 by t = 11.8 (last logged point before 4 pi; ratio 0.20). B1 FAIL (needed <= 0.1
within two beat periods). B2 PASS by its rule (H vs |psi| 0.249 -> 0.140, ratio 0.56), but at 4 pi the two H values were
nearly equal, so the run had not yet separated |psi|^2 from |psi|.
Post-hoc continuation (not registered, 10,000 knots, t = 12 pi): H vs |psi|^2 -> 0.020 at t ~ 29 and 0.016 at t = 37
(sampling floor ~0.013): fully relaxed to Born. H vs |psi| plateaus at ~0.08-0.12 (never relaxes).
Reading: knots steered by the 2D layer's wave forget their starting odds and settle on |psi|^2 specifically, with no Born
rule put in; relaxation took ~5 beat periods here (slower than registered). Caveat: the guidance law is assumed, not yet
derived from the gyre; it is nonlocal for entangled knots, as Bell's theorem requires.

## v125 — deriving the steering rule: knots carried by the 2D layer's superflow (2026-12-08), pre-declared guide_predeclared.md (50e42abe)
2D Gross-Pitaevskii superfluid, vortex-antivortex pair, uniform background flow v_s = 0, 0.049, 0.098, 0.147.
G1 registered FAIL: raw x-velocities were offset by a +-0.012 drift already present at v_s = 0 (my initial pair setup in the
periodic box), giving 25%/12%/8% deviations. Relative to that baseline, the added flow moves each vortex by exactly v_s:
1.0006/1.0011, 0.9993/1.0008, 0.9997/1.0005 (vortex/antivortex). G2: pair-induced y-velocity 0.0097 (expected ~0.016 minus
image effects), unaffected by v_s.
Reading: a knot in a superfluid 2D layer is carried at the layer's flow velocity grad(phase) - the steering law - to 0.1%.
Caveat: GP is nonlinear; v124's pilot wave was linear.

## v126 — Bell test with linked knots steered by the 2D layer (2026-12-08), pre-declared bell_predeclared.md (611d4e42)
Two pre-result code fixes disclosed in bell_predeclared.md (spectral velocities; finer grid), made because the built-in
equivariance cross-check (trajectory E vs |psi|^2 E) failed; criteria unchanged.
Linked pair: E (trajectories) = -0.698, -0.682, +0.674, -0.696; E (|psi|^2) = -0.651, -0.651, +0.651, -0.651.
S (trajectories) = 2.75, S (|psi|^2) = 2.60 (local limit 2). B1 PASS. Residual trajectory-vs-grid offset ~0.03-0.05 per E
(numerical; ~3 sigma), so the honest figure is S ~ 2.6-2.75.
Product (separately steered) control: S = 1.34. B2 PASS.
B3 FAIL narrowly: changing only b flips knot 1's outcome in 4.8% of pairs (threshold 5%); a local model gives exactly 0.
Reading: knots steered by a joint (configuration-space) wave on the 2D layer violate Bell's inequality as quantum mechanics
does; separately steered knots do not. Open: how the gyre's 2D layer comes to hold a JOINT wave for many knots (a superfluid
layer in physical space, as in v125, holds one-knot flows; entanglement needs the layer's information to be configuration-like).

## v127 — a 2D bit layer can hold linked knots' joint state (holographic code) (2026-12-08), pre-declared holocode_predeclared.md (8cd57daa)
Each knot = logical bit of the [[5,1,3]] perfect code over 5 balls; two knots linked across 10 balls.
H1 PASS: CHSH from patch-local operators = 2.8284 (exactly 2 sqrt 2). H2 PASS: link costs exactly 1.000 bit of the sea.
H3 PASS: erasing any 2 of a patch's 5 balls leaves the knot recoverable (10/10); erasing 3 leaks it (10/10).
Reading: the joint (entangled) state needn't live in any fluid field: it can be held as information spread across the sea's
balls, robust to local damage, with each link costing one bit (consistent with the area-law bit counting of v75).
Standard result, expected; not shown: that the gyre's sea IS such a code, or how this information form couples to the
pilot-wave steering of positions (v124-v126). That bridge is the open structural problem.

## v128 — bridge design + T1 no-signalling (2026-12-08), pre-declared nosignal_predeclared.md (6b93e49a)
Bridge design (Bryce: throats tunnelling 2D->3D, light-in-water): ER = EPR - linked knots share a throat through the 2D layer;
storage = throat (one bit = one throat area unit, Ryu-Takayanagi style, tying to v75); steering = refraction/ray-following of
the 2D layer's wave (pilot-wave law = eikonal); throats non-traversable (no signals). Tests T1 (no-signalling), T2 (bit =
minimal cut), T3 (steering built from the throat network).
T1: knot-1 outcome odds vs knot 2's setting (4 settings, 2 knot-1 settings): from the wave, spreads 5e-14 and 9e-14
(N1 PASS); from steered knots, spreads 0.012 and 0.015 (limit 0.039, N2 PASS). With v126's 4.8% individual flips:
hidden-level connection, no usable signal - the throats behave as non-traversable. T1 PASS (expected).

## v129 — T2: entanglement = narrowest throat (2026-12-08), pre-declared t2_predeclared.md (7e773b52)
4 perfect 6-ball blocks ([[5,1,3]]-derived AME states, AME property verified), tree network, 18 boundary balls.
All 306 contiguous boundary arcs: S (bits) = minimum cut (links) exactly. T2a PASS (0 violations), T2b PASS (100% equal).
Reading: in this toy sea, the information shared between any stretch of balls and the rest equals the width of the
narrowest throat between them, one bit per link - the storage half of the bridge becomes geometry. Expected (standard exact
RT case); does not show the gyre's sea is built from such blocks.

## v130 — T3: the bridge closes as one working chain (2026-12-08), pre-declared t3_predeclared.md (0ddadd59)
2D storage ([[5,1,3]] patches) -> settings applied only on each knot's own patch (logical phase gates from ZZZZZ) ->
joint amplitudes decoded from the balls alone -> joint wave on the 2D layer -> steered knots (v126 code).
T3a PASS: decoded amplitudes match intended to 2e-16. T3b PASS: CHSH from steered knots = 2.722 (wave value 2.60).
T3c PASS: knot-1 odds spread over b = 0.012 and 0.022 (limit 0.039).
Reading: with settings acting only locally on the 2D sea, the knots in the bulk reproduce Bell correlations without signals.
Scope: decoding map and pilot-wave law are standard inputs (the latter supported by v125); positions/packets are not derived
from the sea, and the sea is not shown to be this code.
Bridge status: T1 (no signals) PASS, T2 (bit = throat link) PASS, T3 (end-to-end chain) PASS.

## NEXT (noted 2026-12-08, at Bryce's request)
After Bryce uploads the Zenodo v130 version (short paper with new Section 8, framework paper PDF, code v130), move on to the
open problems: (1) derive knot positions/packets from the sea; (2) show the sea is code-like and how it coexists with a
superfluid layer; (3) linear vs nonlinear 2D-layer wave; (4) the matter amount (a genuinely bound 3D knot, or a weaker bias).

## v131 (2026-12-08) Open problem 1, first test: self-generated guide wave ("wake")
Knot ticks at its de Broglie clock, each tick leaves a ripple J0 in the 2D layer that decays with memory Me; knot is pushed by its own past ripples (walking-droplet mechanism). Harmonic bowl, 60 stiffnesses.
- v131 (45d0931a): P1 PASS (high-memory radii 27.7x less smooth than control), C1 PASS, P2 FAIL (no plateaus, so no half-wavelength levels). Overall FAIL.
- v131b follow-up (4fe7620d): pooled radius histogram. Me=40 shows one broad peak at 0.47, no levels. Q1 FAIL, Q2 FAIL. Disclosure: the control histogram is spiky because each control run is a sharp ring; the peak rule did not anticipate this. Verdict unaffected.
- Reading: in the simplest discrete-kick model at C=0.005, gam=0.2, long memory makes the orbits disordered but does not quantize them. Not tried: intermediate memory (Me 5-20), continuous-time (Oza-Rosales-Bush) integration, smaller kick per tick. Positions are still not derived from the sea.
- Standing caveat: even if it works, this is a single-particle mechanism and cannot replace configuration-space guidance for Bell (v126).

## v132-v133 (2026-12-08) Open problem 1 continued: continuous pushes, memory sweep
- v132 (0d5f6636): continuous-time wake model (wake3.py), Me 5-30, slope-0.15 plateau rule. S1 FAIL (no Me with >=2 half-wavelength-spaced plateaus); control S2 PASS. Overall FAIL.
  Unscored: Me 10-15 curves clearly show steps (flat then jump) near 0.44, 0.93, 1.45, 1.95; the 0.15 slope cutoff missed slightly tilted steps. Orbits round (roundness ~0) for Me<=10, wobbly above.
- v133 (01fc3417): replication on fresh data (seed 1, new 80-point grid), ladder {0.44,0.93,1.45,1.95} fixed from v132 (disclosed post-hoc choice). Occupancy within 0.08: Me=15 0.738 (pass), Me=10 0.537 (needed 0.65, fail), control Me=2 0.362 (pass; chance ~0.32). Overall FAIL (near miss).
  Unscored: misses cluster at ~0.68 (both Me) and ~1.18, ~1.68 (Me=10) -> hypothesis: quarter-wavelength ladder 0.44+0.25n. Next: register that on fresh data.
- Status: first real sign the knot's own wake sorts orbits into levels (Me=15 replicates on fresh data at 2x chance), but no registered PASS yet.

## v134 (2026-12-08) Theory-derived orbit ladder vs simulation: PASS
- orbit_theory.py: steady circular orbits of the wake model (Oza-Rosales-Bush style force balance). Stable bands (dkappa/dR<0) recur every ~0.5 wavelength, with forbidden gaps between, and overlapping stiffness ranges (theory predicts several orbits stable at once).
- Pre-registered (dcc1118a), fresh data (seed 2, new 70-point grid), hit = within 0.05 of a theory-stable radius at that stiffness.
  Me=10: hit 0.743 vs control 0.157, 4 bands. Me=15: hit 0.657 vs control 0.286, 4 bands. H1/H2/H3 all PASS -> PASS.
- Unscored: misses cluster at 0.65-0.72 and 1.14-1.23 (and 1.43-1.48 at Me=15), at or just inside the theory's forbidden-gap edges. Likely non-circular (wobbling) orbits that the static stability criterion does not describe. Next: noise + many starts (ingredient C), then speed-dependent wavelength (ingredient B, de Broglie).
- Meaning: the knot's own wake alone sorts its orbits onto a ladder predicted from the equations in advance. This reproduces the known walking-droplet result inside the gyre model; it is not yet de Broglie (wavelength fixed by the medium, not by speed).

## v135 (2026-12-08) Ingredient C: background jiggle + two starts: FAIL
- Pre-registered (4386072e). Three points where static theory gives 2-4 coexisting stable rungs; starts at rest vs on outer rung; sigma 0-0.03.
- E1 PASS (starts agree, TV<0.2, at sigma 0.01 and 0.03); E2 FAIL (without jiggle the starts already agree at 2 of 3 points); E3 FAIL (only 19-32% of time within 0.07 of a rung; 65-84% "gap").
- Unscored diagnosis: at these stiffnesses the circular orbits are dynamically unstable to WOBBLE. Me=10 k=0.015: radius oscillates 1.20-1.41 around the 1.32 rung. Me=15 k=0.009: leaves outer rung, wobbles 1.1-1.7 around the 1.41 rung. Me=15 k=0.012: chaotic, 0-3.5.
- Lesson: the static rule (dkappa/dR<0) only checks the radius direction; it does not catch wobble instabilities, so it over-predicts coexisting rungs. v134 still stands because it scored mean radius, which averages a wobble back onto the rung. Rung-coexistence (multistability) is NOT supported at these points.
- Fix if revisited: linear (wobble) stability of circular orbits, Oza et al. 2014 style; or score wobble-averaged radius defined in advance.

## v136 (2026-12-08) Ingredient B: de Broglie wavelength (k = ALPHA*speed): FAIL (2 of 4)
- Theory (orbit_theory_db.py): with DB ripples, rungs fall at fixed speed x radius (steps ~0.07 = half the de Broglie constant), the Bohr-like rule; FIX rungs fall at fixed radius.
- Pre-registered (46c9802f). FIX sims: 86%/82% on FIX ladder vs 32%/52% on DB (G3 PASS: test discriminates).
  DB sims: 34%/20% on DB ladder (G1 FAIL), not >=1.5x their FIX-ladder rate (G2 FAIL).
  G4 PASS: DB hits on the same rung at the two speeds have speed x radius equal within 0-4% while radius shrinks ~20% (6 rungs, n=1-3 each; small numbers).
- Unscored: DB speed jitter sd ~0.02 (~9%) vs ~0.006 FIX: speed sets wavelength, uneven wake feeds back into speed. Candidate fix (physically motivated): wavelength set by the clock's accumulated phase, i.e. a time-smoothed speed, not the instantaneous speed.

## v137 (2026-12-08) de Broglie wavelength from smoothed speed: PASS (4 of 4)
- Pre-registered (fb6c716b). Only change from v136: ripple k = ALPHA*ubar, ubar = moving average of speed over tau = Me = 10 ticks (single physically chosen value, no tuning); fresh seed 4.
- DB sims on DB ladder: 88% (C=0.008), 82% (C=0.012) [G1 PASS]; on FIX ladder 24%/30% [G2 PASS]. FIX sims: 86%/80% own vs 34%/50% DB [G3 PASS].
- G4 PASS (Bohr signature): for 6 rungs hit at both speeds (n=2-10 per rung), speed x radius ratio 1.005-1.032 while radius ratio 0.81-0.84.
- Meaning: a knot steered only by its own wake, with wavelength set by its clock (de Broglie), settles onto orbits whose speed x radius comes in fixed steps (Bohr-Sommerfeld-like angular-momentum ladder) independent of speed, as quantum mechanics requires and walking droplets do not show.
- Caveats: the de Broglie constant ALPHA (the analogue of h/m) is put in by hand; the smoothing fix was chosen after v136 failed (disclosed) but registered before this run; classical single-particle model, says nothing about two-particle/Bell guidance; scored on wobble-averaged radius.

## Correction to v137 wording (2026-12-08)
v137's ladder has speed-independent angular-momentum steps (the key Bohr property), but the step is pi*hbar/m, not hbar/m:
rungs are lambda/2 apart (zeros of the borrowed droplet J0 ripple), whereas Bohr-Sommerfeld (n*lambda = 2*pi*R) gives lambda/(2*pi).
"Bohr's rule" in v137 text should read "Bohr-like (speed-independent) angular-momentum steps, step pi*hbar/m".

## v138 (2026-12-08) Sea-derived (Klein-Gordon) wake: FAIL; two theory results
- kgwake.py: knot's ripple = 2D KG Green's function read at its own ticks (paraxial cos(pi d^2/(c^2 s))/s). Local wavenumber = (w0/c^2) x (average speed over the lag): de Broglie with smoothing comes out automatically (no hand-put ALPHA or tau). Lag off-by-one bug found and fixed before registration.
- Theory (kg_theory.py, discrete-map steady orbits): (1) rung edges in speed x radius coincide across a 40% speed change -> speed-independent angular-momentum ladder survives; (2) step ~0.19 in u*R = ~8.5 hbar/m (hbar/m = c^2/2pi), NOT Bohr's hbar/m. Rough reason: rungs are set by chords across the orbit (phase ~4uR/c^2), not by wrapping around it.
- Sims (3b04f2b9): K1 FAIL (hits 0% / 2%), K2 nominal, K3 FAIL (no rung hits). Overall FAIL.
- Unscored diagnosis: knot cannot self-start (no linear walking push); in the bowl, turning slows it below the threshold speed and it stalls at the centre. Only wide orbits in the softest bowls survive (R 3-5).
- Lesson: drag + self-propulsion is a droplet feature, not a vacuum one. A knot in the vacuum should be frictionless and inertial; the wake should act as a small steering force, not an engine. Next design: inertial, drag-free knot in a bowl, wake as perturbation; ask whether the wake selects orbit radii, and with what step.

## v139 (2026-12-08) Frictionless inertial knot + causal sea-derived wake: PASS (ground orbit)
- inert.py: bowl, no drag, no self-propulsion; wake impulses from full causal 2D KG Green's function (light cone enforced; tau floored at 0.5 tick).
- Theory: tangential wake force is a steady trend with small wiggles -> NO ladder of excited orbits. Physically consistent (radiating) sign: inward spiral that stops at a single ground orbit R_g = 0.439 (w=0.08), 0.317 (w=0.12). Opposite sign: runaway.
- Registered (25e86cbf): I1 PASS (all 16 runs end at 0.437 / 0.3155 from starts 0.3-2.4), I2 PASS (all runaway starts R0>=0.9 grow >1.3x, to R~4.4-7.1).
- Unscored robustness: R_g unchanged for tau floor 0.25-0.75 (shifts 6-7% at 1.0) -> not a regularization artefact. R_g DOES depend on wake memory (Me 5->40: 0.545->0.339 at w=0.08), and R_g^2/(hbar/mw) = 0.69, 0.54 at Me=10 -> not Bohr scaling.
- Meaning: the classical-atom collapse is halted at a finite smallest orbit by the knot's own sea wake (a ground state, reached from any start). No excited states yet; size set partly by the medium's memory, not by hbar/m alone.

## v140 (2026-12-08) Add clock time dilation (knot ticks in proper time): ground orbit destroyed (theory confirmed, PASS)
- Theory first: long memory alone (Me up to 320) still gives one ground orbit, no ladder (returning wake is always in step because the knot's clock = sea frequency). Adding time dilation (v122) was expected to give de Broglie phase-harmony rungs (~2 hbar/m steps).
- Instead: with dilation the steady tangential wake force has ONE sign at all R (it flips sign vs v139): no zero crossings, no ground orbit, no ladder.
- Registered (03d96aed): D1 PASS (v139 sign: all starts pushed out to the speed limit R~4.7 = c/w), D2 PASS (other sign: all collapse). 
- Consequence: v139's ground orbit depends on ignoring time dilation; it is NOT robust. Downgrade v139 to "model-dependent".
- Diagnosis: the hand-built impulse model has a free coupling sign and no energy bookkeeping. With dilation, the knot ticks below the sea's gap frequency, so whether it radiates or absorbs cannot be decided by hand. Next: a self-consistent simulation (2D Klein-Gordon lattice field + knot coupled through one Lagrangian), so energy is conserved and the sign is not chosen.

## v141 (2026-12-08) Self-consistent sea + knot (2D Klein-Gordon grid, internal clock in proper time, one Lagrangian-style coupling)
- No hand-chosen sign; energy functional tracked (~6% grid offset, not dt-dependent; disclosed). Bowl wb=0.05, 9 starts R0=2-10, T=4000. Registered 5bba9d22.
- S1 ground orbit: NO. S2 ladder: NO. S3: n/a. (Scorer crashed on a variable-shadowing bug; scored by hand from the log with the registered criteria; disclosed.)
- Every knot spirals INWARD, slowing (drift ~2-3e-3 early, ~1-2e-4 late); R0=2 collapsed (R_end 0.07). Consistent physics decides the energy flows from the orbiting knot into the sea: the classical-atom collapse, now with nothing chosen by hand.
- Supersedes v139/v140 hand-model conclusions on this point.
- Next (intuition, user-proposed direction): add the sea's own background jiggle as a real field fluctuation (zero-point spectrum, energy hbar*w/2 per mode with hbar = m c^2/w0 = 1). Known benchmark (stochastic electrodynamics, Boyer/Marshall): radiation loss + zero-point jiggle reproduces the quantum harmonic-oscillator ground state. Sharp prediction available: <R^2> = hbar/(m wb) = 1/wb = 20 in these units.

## v142 (2026-12-08) Sea zero-point jiggle (SED-type) vs collapse: FAIL (runaway heating)
- Lattice KG sea filled with zero-point field (hbar w_k/2 per mode, hbar=1; energy exact at start; dt=0.1 measurement offset 5%, disclosed). Periodic box, no sponge. Registered f77180fe.
- Z0 FAIL: no-jiggle control <R^2>=11.6 (collapse slower than the threshold 5 I guessed). Z1-Z3 FAIL: with jiggle the knot heats catastrophically, <R^2> ~1e9-1e14 (target 20); R grows from ~2 to 10-16 by t~500, then runs away (thousands to millions by t=3000); some runs exceed the sea's speed limit (speed correction clipped).
- Reading: the classical knot draws energy without limit from the zero-point field's huge high-frequency reservoir (the classical "UV" problem). This parallels a known weakness of stochastic electrodynamics: it works for linear oscillators with exact radiation reaction but fails for nonlinear couplings (SED hydrogen has been reported to self-ionize).
- Where open problem 1 stands after v131-v142: (a) a knot's own wake can sort orbits onto a speed-independent angular-momentum ladder in driven-damped (droplet-like) models; (b) in a fully self-consistent frictionless model the knot simply radiates and collapses; (c) adding the classical zero-point sea makes it run away instead. Classical knot + classical sea reproduces the classical problems, not the quantum fix. Positions are not yet derived from the sea.

## v143 (2026-12-08) Reframe: the 2D layer as a local reversible gate network (2D quantum walk) in a bowl
- Theory: split-step walk is 2x anisotropic (fixed by doing the y-shift in the rotated coin basis -> isotropic 2D Dirac continuum, to 1e-6; disclosed). Gate rule fixes the mass: m_eff = 0.3112 (theta 0.15), 0.5475 (theta 0.25); rest quasi-energy 2 theta.
- Registered (b56f2d88), wb = 0.02, both theta:
  Q1 PASS: level spacings 1.00/1.98 wb (theta .15), 1.00/1.98 (theta .25) -> hbar*wb steps.
  Q3 PASS: ground <r^2> 162.0 vs 160.7; 91.7 vs 91.3 (= hbar/(m wb), within 1%).
  Q4 PASS: zero-point shift 1.003 wb, 1.003 wb.
  Q2 FAIL as registered: degeneracies 2,4,6 instead of 1,2,3. Cause: the coin makes the layer's particle spin-1/2, which doubles every level. Physically correct; the registration forgot spin. Verdict stays FAIL (disclosed).
- Meaning: a code-like 2D layer (local reversible gates) carries the quantum ladder with hbar/m fixed by its own gate rule, plus spin-1/2, with no tuning; the quantization lives in the layer. Known physics (quantum walks -> Dirac), so a consistency result, not a discovery. Knots read the layer out via guidance (v124-v127).
- Still open for problem 1: the knot's position readout from this layer within one model (gate layer + guided knot), and why the layer is linear/unitary (ties to problem 3).

## v144 / v144b (2026-12-08) Knots read out positions from the gate layer (one model)
- Readout rule: knots move only at the two shift sub-steps, hopping with the layer's own transport probabilities (Bell-type, discrete). Registered fd76ca8f.
- v144 as first run: PASS (R1 TV<=0.019; R2 TV 0.80->0.015, <r^2> 161.6 vs 162.0; R3). BUT implementation bug (disclosed): the second state picked was the ground state's spin partner (levels are spin-doubled, v143), so the layer was stationary, not the registered ground+first-excited mix. That run does not count as the registered test.
- v144b, the registered design executed correctly (sel[2] = first excited, 1.96 wb): R1 PASS (TV<=0.021), R3 PASS (start TV 0.87), R2 FAIL (TV ~0.08 at 1000 steps; plateau ~0.05 to 4000 steps; knots <r^2> 212-213 vs layer 233.5). Overall FAIL.
- Unscored diagnosis: every step moves a knot exactly +-1 in x and +-1 in y, so each knot's (x mod 2, y mod 2) class is conserved (up to a global flip). Wrong-start knots stay at 25% per class; the layer holds 28/22/22/28; equilibrium-start knots match (0.279/0.223/0.217/0.282, <r^2> 234.1). A lattice (checkerboard) artefact that blocks relaxation, not a failure of the layer physics.
- Fix for next test: let readout mix parity classes (e.g. physical position = 2x2 block, or a rule that permits staying put), registered in advance.

## v145 (2026-12-08) Block-level readout from the gate layer: PASS
- Registered f541295e. Knot position = 2x2 block; at each shuffle a knot moves back / stays / forward with the layer's exact block-level probability flows (Bell-type rule with block beables). Staying lets knots change checkerboard class (fixes v144b).
- Same layer state recipe as v144b (ground + first-excited, moving). R1 PASS (TV eq max 0.021); R2 PASS (wrong start TV 0.856 -> 0.019 at 1000 steps; <r^2> 231.4 vs layer 234.0, 1.1%); R3 PASS.
- Unscored 4000-step run: TV 0.018, <r^2> 234.5 vs 234.0.
- Disclosure: the first-excited level is 4-fold degenerate (spin x orientation); ARPACK picks an arbitrary vector in it each call, so the two runs used different moving states. Both pass.
- Meaning (closes the v143-v145 chain inside one model): a code-like 2D gate layer carries quantized levels with hbar/m fixed by its gate rule plus spin-1/2 (v143), and knots steered by the layer's own probability flows read out positions that relax to the Born rule |psi|^2 from a wrong start (v145). Positions are now derived from the layer, not put in; the remaining open question is why the layer is linear and unitary (problem 3).

## v146 (2026-12-08) Open problem 3: no-signalling forces a linear layer (Gisin-type test in the gate model): PASS
- Registered c2ec6c35. Bob's half of an entangled pair is a packet on a 1D gate layer; Alice's measurement choice prepares {L,R} or {(L+-R)/sqrt2}. Optional intensity-dependent phase (strength lam).
- N1 PASS: lam=0, max difference in Bob's average pattern 4e-16 (no signal). N2 PASS: lam=0.1 -> 0.22, lam=1 -> 0.43 (Alice's choice visible to Bob). N3 PASS: lam 0.01 gives 0.042 (ratio 0.19, near the top of the 0.05-0.2 window: slightly sublinear).
- Meaning: if the 2D layer links distant 3D regions (ER=EPR, v129-v130) and those links carry no signals (v127), the layer's rule must be linear; even a 1% nonlinearity opens a faster-than-light channel. Reversibility/norm conservation is separately required for the Born-rule readout to conserve total probability (v145 equivariance), so linear + norm-preserving = unitary. Known theorem (Gisin 1990; Polchinski 1991), here checked inside the gyre's own layer model.
- What this does NOT do: derive no-signalling itself, or explain why the layer is a gate network rather than something else. Problem 3 is reduced to: causality + information conservation in the layer -> linear unitary layer.

## v147 (2026-12-08) Open problem 2: is the gate layer a superfluid (circulation in h/m packets)? FAIL
- Registered 0a856735. Vortex states n=+1,+2,-1 and n=0 control on the v143 gate layer (m_eff 0.3112 -> h/m = 20.19). Flow from the layer's own shift fluxes, averaged over 20 steps.
- n=+1: Gamma(r=8..20) = 8.4, 15.9, 25.2, 33.4; n=+2: 12.6..43.2; n=-1: -23.5..-7.8; n=0: 2.3, 5.1, 9.0, 14.1 (not zero, grows like a turning wheel). V1-V4 all FAIL.
- Unscored: subtracting the n=0 background does not give clean packets (n=+1 ratio 0.30->0.96, n=-1 1.28->1.09, n=+2 0.26->0.72): sign-dependent, so spin and vortex interact.
- Reading (tentative): the layer's particle is spin-1/2, and its flow includes a spin (magnetization) current (Gordon decomposition). Superfluids of spinning particles do not have strictly quantized circulation (Mermin-Ho). The layer looks like a SPINOR superfluid, not a simple scalar one.
- Next (to register): (a) a scaling test: spin-current share should shrink as m x packet size grows (spin current ~ 1/m); (b) circulation of the convective part only (Gordon split) should give h/m packets.

## v148 (2026-12-08) Gate layer as a SPINOR superfluid, out-of-sample: FAIL (close; partial support)
- Rules found after v147 (disclosed): A spin-current circulation 2 pi r^2/(m s^2); B [Gamma(+1)-Gamma(-1)]/2 = h/m. Tested on new coin angles / packet sizes. Registered c7836ddf.
- S2 (h/m packet from the flipped-vortex difference): 6/8 within 10% (theta .15 large packet 20.85, 21.33 vs 20.19; theta .3 all four 9.33-10.03 vs 9.17); fails for theta .15 small packet (16.9, 17.7: 13-16% low).
- S1 (spin law): 4/8: theta .15 within 4-12%; theta .3 measured ~27-29% above the law (4.20 vs 3.30, 7.46 vs 5.87, ...).
- S3 (mass ratio 2.201): 2.128 (large packet, pass) and 1.805 (small packet, fail).
- Reading: the flow does split into a spin part and an ordinary part, and the ordinary part carries the h/m packet with the gate-derived mass when the packet is large compared with the vortex core and the particle's Compton length (1/m); the simple spin law misses by ~27% for the heavier particle (likely relativistic/lattice corrections not in the Pauli formula). Not a registered pass.

## v149 (2026-12-08) Large packets; which mass sets the swirl? FAIL
- Registered 15e9f218. Flipped-vortex packet constant across size and radius (21.5-21.9 at theta .15; 10.04-10.09 at theta .3) but neither m_eff (+6-10%) nor m0 (2.5-4.6%) within 5%; my expectation (m_eff) wrong for these states.
- Unscored diagnosis: flow-meter is accurate (plain packet with exact upper-band spinor moves at group velocity k/m_eff, error 0.3-1.4%). A plain packet with the fixed (1,i) spinor moves as if mass 0.2903 / 0.6246, matching the vortex values (0.2896 / 0.624): the offset is from state preparation (lower-band admixture), not the layer.

## v150 (2026-12-08) Band-projected vortices carry h/m_eff: PASS
- Registered c8abdc57. Vortex states projected in momentum space onto the layer's upper band. Packet vs 2 pi/m_eff: -0.84%, -0.49%, -0.39%, -0.16% (theta .15); -0.20%, -0.12%, -0.09%, -0.04% (theta .3). Q1 PASS (<3%), Q2 PASS (spread <1%).
- Spin-only control (recorded, not scored): 7.58/13.47 (theta .15), 4.00/7.11 (theta .3) at r=0.6s/0.8s; simple spin law 2 pi r^2/(m s^2) under-predicts by ~4% (light) and ~21% (heavy): unresolved wrinkle.
- Problem 2, as far as taken this session: the code-like gate layer IS a superfluid of spin-1/2 particles: its ordinary flow has radius-independent circulation in exact h/m packets with m fixed by the gate rule (v150); on top sits a spin current (Mermin-Ho-type, magnitude formula off by up to 21%). Code properties: reversible local gates (by construction), linear by no-signalling (v146), holographic-code properties shown separately (v128-v130). Not shown: error correction within this walk layer itself; full spin-current formula.

## v151 (2026-12-08) Problem 4 restated: how strong must knot washout be? (standard rate equations)
- Diagnosis of the 1e5 excess (from v103-v121): knots set at the Planck flash, where the expansion is as fast as any knot process,
  so nothing washes out the twist bias; the full bias survives (v121 eta 8.4e-5).
- Registered f0cee126. Leptogenesis-type Boltzmann equations (knots tie/untie like a heavy species decaying/inverse-decaying).
  C1 PASS (code check vs published fit): ratio 0.98, 0.93, 0.92 at K=10, 100, 1000.
  C2: required washout K* = 2.7e4 (knots must tie/untie ~27,000x faster than the expansion when they set).
  C3: if untying runs at the knot's own clock (Gamma ~ M), matter-carrying knots must have M* = 2.6e13 GeV (2.1e-6 M_P).
- Cross-check: v105 (a different argument) needed heavy-knot release at T ~ 8e12 GeV: within ~3x of M*.
- Problem 4 is now one question: does the gyre have a natural knot mass (or setting temperature) near 1e13 GeV?
  Candidate to test first: light breather/oscillon knots (v111): a sine-Gordon breather's mass 2M sqrt(1-w^2) can sit far below the kink scale.

## v152 (2026-12-08) Route 1: does the torsion-bounce "marble" + post-bounce inflation set the knot scale? FAIL
- User's picture: the flash is not from nothing; a dense marble of infalling parent matter bounces (Popławski Einstein-Cartan bounce). Literature: bounce near T_cr ~ 9.4e31 K (~8e18 GeV); particle production gives finite inflation WITHOUT reheating.
- Registered 9821c77b; amended 9fadd1f6 before any T_end was computed (disclosed): the registered small-closed start recollapses at N~1 (checked with beta=0); used the large-universe (flat) limit, bounce at T_max = 9.9e18 GeV.
- Result: beta fixed only by 60-70 e-folds -> log10 beta = -1.13895 (60) / -1.13890 (70) (tuned to ~5 digits, at the edge of eternal inflation). T_end = 4.16e18 GeV for both, and for start offsets 1e-4..1e-2. Needed ~2.6e13 GeV: 1.6e5x too hot. B1 FAIL.
- Reading: in this model the universe stays within ~2x of the bounce temperature through inflation (particle production keeps it hot) and there is no reheating stage to lower it. The marble does not by itself supply the 1e13 GeV setting scale.
- Next: route 2 (inheritance of the parent's matter excess through the bounce, diluted by particle production).

## v153 (2026-12-08) Route 2: can an inherited matter excess survive the post-bounce inflation? FAIL (at the bounce)
- User's picture: the parent's matter is pushed violently through the 2D-3D barrier (shear-like) and carries its excess in.
- Registered 7bd0af5e. Same v152 bounce model, 60 e-folds. Entropy per comoving volume grows by 10^76.9 between bounce and end of inflation.
- I1 FAIL: even with a generous 10 baryons/photon at the bounce, inherited eta after inflation <= 10^-75.9 (needed 6.1e-10).
- I2: crossing matter survives only if it arrives within the last ~8.3 e-folds of inflation (N >= 51.6 of 59.9).
- Reading: inheritance at the bounce is erased by the same inflation that solves flatness/horizon. Route 2 survives only as a LATE crossing (end of inflation), which needs its own timing mechanism; not provided by the bounce model.
- Side question from user (shimmering pink-purple geometric glitter): nothing in the framework predicts visible effects; oil-sheen colours are thin-film interference. Mentioned migraine aura / eye check gently in case it is a personal observation.

## v154 (2026-12-08) Condensing sea: expulsion of untranslated twist and locking-in of knots (Meissner + Kibble-Zurek): FAIL (2/4)
- User's idea: as the marble's sea condenses (like a superconductor), untranslated twist is pushed to the surface (forming the spherical barrier); knots lock in at condensation, not at the flash.
- Registered 5c4daaee. 2D TDGL superconductor with gauge field (engineering checks pass), kappa=2, 48 xi box, applied flux ~7.3 quanta (below Hc1) = "untranslated twist".
- M1 PASS: above Tc no order (|psi| 0.007). M2 FAIL: no expulsion; interior B/B0 = 1.05-1.15 at the end (field-cooled flux trapping, as in real type-II samples).
  M3 FAIL: zero vortices left at T=0.5 Tc for both cooling rates (all KZ pairs annihilated before the count; protocol counted too late).
  M4 PASS: every applied-flux run ends with exactly 4 trapped vortices, net winding = trapped flux (3.3-3.6 quanta), same for fast and slow cooling.
- Reading (interpretation, unscored): symmetric knot-antiknot pairs all annihilate; what survives is the NET twist present at condensation, trapped as whole knots, independent of cooling rate. Suggests a different matter mechanism: matter excess = net untranslated twist caught inside the marble when its sea condensed (not a small bias acting repeatedly). Open: what sets the amount of trapped net twist relative to entropy; what sets the condensation temperature.

## v155 (2026-12-08) Kibble-Zurek count at half-condensation: FAIL (protocol)
- Registered 1d24bd89. tauQ 100/400/1600 x 2 seeds, count when interior |psi| >= 0.5 sqrt(1-T).
- K1 FAIL, K2 FAIL (mean nv 1, 1, 368; exponent -2.1), K3 PASS (no locking-in above Tc).
- Protocol flaw (disclosed): for slow cooling the trigger fired at T=0.9999 where 0.5 sqrt(1-T) < the noise level of |psi| -> counted noise winding (~370 'vortices'); for fast cooling by half-condensation only 0-2 vortices remain in a 48-xi box. The box is too small and gauge vortices annihilate too fast to measure KZ here. Not pursued further.

## Step 2 estimate (unscored arithmetic): trapped net twist from the parent's spin
- J/hbar = a* (M/m_P)^2; S_BH = 4 pi (M/m_P)^2 -> twist quanta per unit entropy = a*/(4 pi), independent of mass.
- Needed n_B/s = 8.7e-11 -> a* = 1.1e-9 (parent almost non-spinning). Typical a* 0.1-0.99 -> 8e-3 to 8e-2: 1e8-1e9x too much.
- With post-bounce inflation (v153): needed a* ~ 1e68 (impossible).
- Same conclusion as v108 (a* ~ 4e-10). Pattern across v104-v155: every natural twist source in the model is far TOO STRONG; the matter amount needs a suppression of 1e5 (knot bias) to 1e9 (parent spin) that nothing in the model yet supplies.

## v156 (2026-12-08) "Only what fits translates" (user's idea: 2D info must match the seeded 3D bubble): toy PASS, gyre number FAIL
- Registered 509f7c3a. Fixes before any T1 result (disclosed): T2 array-shape bug; local op() to avoid re-running holocode.py.
- Part 1 toy ([[5,1,3]] perfect-tensor tree): fit fraction = 2^(bulk-boundary): depth1 0.0566 (1/16), seeded 0.0299 (1/32);
  depth2 5.97e-5 (2^-14), seeded 2.95e-5 (2^-15). T1 PASS. Every seeded fit inherits the seed's logical value exactly (error 0). T2 PASS.
- Part 2 gyre numbers: C-a generic knot 25 links -> 2^-24 = 6.0e-8: 74x below knot-bias target (4.4e-6), 54x above parent-spin target (1.1e-9). F1 FAIL (needed within 10x).
  C-b 43 links 2.3e-13; C-c kink 4.52 -> 0.087; C-d area bits -> ~0. All far off.
- Reading: the matching mechanism is real and gives natural exponential suppression with the seed pattern inherited exactly; with the gyre's own knot size it lands between the two routes' targets but within neither. Assigning one bit per link is itself an assumption.

## v157 (2026-12-08) The sea's "immune response" to a fractional intruder (fluxoid quantization): FAIL
- User's idea: the universe is the sea's response walling off an intruder to restore equilibrium; matter = imperfect compensation.
- Registered cfd047a0. TDGL sea + fixed thin flux tube of f quanta at the centre, cooled through Tc (tauQ 400). Fix before any result (disclosed): measuring function was missing an argument.
- Kept whole knots n: f=0.3 -> 1, 0.7 -> 1, 1.3 -> 2, 2.6 -> 3: the sea ROUNDS UP (pulls in a whole extra knot), not to nearest. P1 FAIL.
- Total flux inside loop (half-size 8 xi = 4 lambda): 0.556, 1.036, 1.967, 2.849 (vs n): compensation incomplete for f=0.3 and 2.6. P2 FAIL.
- Reading (unscored): the response is dynamical (state set while condensing), not the equilibrium nearest-integer; it seals the intruder inside whole knots, adding rather than removing twist. Does not supply a small leftover.
- Session note: recent string v152 FAIL, v153 FAIL, v154 2/4, v155 FAIL, v156 toy pass / gyre FAIL, v157 FAIL. Per the user's rule, stopping here for the day.

## Correction note (2026-12-08): v112 follow-through numbers (wide knot "3x too little") predate v113's factor-2 rim fix and are superseded; the standing bracket is v113: rigid 240x too little, fully stretchy (c=+1) 6x too much.

## v158 (2026-12-08) Cavitation-wall picture: how much must the wall stretch the medium? (target)
- User's picture: empty cavitation bubble; knots are drawn in through its wall where the medium is under tension. Matter per knot = 3.42e-5 x exp(-B), needed B* = 12.3.
- Registered bb08781e. v113 chain (K/U 20.46, 720-deg knot, whole-chain phase-slip search) with uniform stretch a.
- W1 PASS (a=1: B=17.825 vs 17.8). W2 PASS (monotonic): a = 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.7, 2.0 -> B = 17.8, 14.4, 11.6, 9.36, 7.46, 5.88, 3.45, 1.16.
- Target: a* = 1.176 (wall stretches grain spacing by ~18%); within x2 of the matter amount for a ~1.15-1.20.
- Gap (stated in advance): the gyre has no equation of state for grain spacing, so the wall stretch is not yet derived. Plausibility only: many real materials cavitate/fail near 10-20% strain. Next build: an equation of state for the gyre's grains (energy vs spacing), from which the cavitation (spinodal) stretch follows without fitting.

## v159 (2026-12-08) Self-balancing filling of the cavitation bubble (user: light inside rebalances what comes in)
- Registered 94bd92b9. Light enters freely, knots tunnel with exp(-B(a)) (v158 curve); wall stretch relaxes as the bubble fills, a(s) = 1 + (a0-1)(1-s)^q.
- Independence from opening speed is built into this model (stated, not claimed).
- Target: the tearing stretch at opening must be a0* = 1.248 (q=1) or 1.278 (q=2): ~25-28%, insensitive to relaxation shape. F2 PASS (inside computed range).
- GAP (honest): the gyre as defined has NO cohesion term for grain spacing (energy does not depend on spacing in the ground state), so it is gas-like and cannot cavitate in the usual sense; its tearing stretch is undefined until a cohesion law is added. The gyre's only built-in attraction is gravity (the fold, v114). Next: derive cohesion from the gyre's own gravity (or another existing ingredient) and compute its spinodal stretch, with no fitting; compare with 25-28%.

## v160 (2026-12-08) The gyre's own cohesion (gravity) sets the tearing stretch -> matter amount: G1 PASS (with caveats)
- Registered 8c364c63. DISCLOSURE (in the registration): while deriving the formula I glimpsed that d=3, n=1 gives a_sp = 4/3 and roughly estimated the outcome before registering; tolerance x10 matches earlier convention.
- Equation of state from gyre ingredients: jiggle pressure (ideal-gas-like) + gravity between neighbouring grains (1/r); balance at a=1 fixes the ratio (no free parameter). Tearing (spinodal) stretch a_sp = ((n+d)/d)^(1/n) = 4/3 for d=3, n=1.
- With the v159 feedback model and v158 barrier curve: matter ratio 7.9e-10 (q=1) and 4.3e-10 (q=2) vs needed 1.5e-10 -> 5.3x and 2.9x too much. G1 PASS (within x10).
- Unscored look-elsewhere: n=2 would give 2.35x / 1.28x.
- Caveats (must travel with this result): (1) glimpse before registering; (2) B(a) from a 1D chain, cohesion 3D; (3) ideal-gas jiggle pressure assumed; (4) feedback shape q not derived (factor ~2 spread); (5) the chain rests on the cavitation-bubble picture (knots tunnel in through a stretched wall) and the v113 bias-times-barrier rule; (6) nearest-neighbour pair gravity at grain scale is a strong simplification. Status: first route that lands within a factor ~3-5 of the matter amount on the gyre's own terms; NOT a robust prediction.

## v161 (2026-12-08) Cold test: wall relaxation derived from the same equation of state: H1 PASS, H2 PASS
- Registered fa7f7526 BEFORE any computation. Wall tension = pressure difference; inside pressure ~ light inside (s); stretch follows tau(a) = tau_max (1-s) on the stable branch of the v160 EOS (d=3, n=1). Removes v160's free shape q.
- a(s): 1.333 (s=0), 1.191 (0.1), 1.128 (0.25), 1.069 (0.5), 1.030 (0.75).
- Matter ratio 1.09e-10 vs needed 1.5e-10 -> 1.38x too little; i.e. eta ~ 4.4e-10 vs observed 6.1e-10. H1 PASS (x10), H2 PASS (x3).
- Remaining caveats (unchanged from v160 except q): the n=1/d=3 choice was registered in v160 after a glimpse; B(a) from a 1D chain; ideal-gas jiggle pressure; inside pressure taken proportional to light inside; cavitation-bubble picture and bias-times-barrier rule; nearest-neighbour grain gravity. Twist bias 3.42e-5 and B(a) curve from earlier registered work.
- Status: the cavitation-bubble chain (user's ideas v158-v161) now gives the matter amount within a factor ~1.4 with no number fitted in this step. Strongest problem-4 result so far; still model-dependent, needs an independent 3D check.

## v162 (2026-12-08) 3D embedding of the knot barrier: FAIL - undercuts v161
- Registered a5afdf47 (disclosed in advance: formula alone suggested a drop). Lattice version of the continuum energy in d dims: link K a^(d-2), site U a^d; for a one-grain core in 3D, B_3D(a) = a^2 B_1D(a).
- B_3D: 17.82 (a=1), 16.88 (1.19), 15.51 (4/3) - stretch barely lowers the barrier in 3D (1D: 17.8 -> ~6).
- Matter ratio 9.5e-13 vs needed 1.5e-10 -> 157x too little. J1 FAIL, J2 FAIL.
- Consequence: the v161 near-hit (1.4x) relied on the 1D scaling of the knot barrier under stretch; with 3D scaling the cavitation-wall route returns to ~2 orders too little. v158-v161 should be read as "works in 1D, fails once the 3D volume factor is included". Caveat: the one-grain-thick core and the a^2 rule are themselves simple; a true 3D knot simulation remains the real test.
- Session: per user, moving to less demanding work after this failure.

## v163 (2026-12-08) Knots cross in the 2D->3D transition layer at the wall (user's "atmosphere/aurora" gap): FAIL (closer)
- Registered a2330d2b before computing. In the boundary layer the geometry is the boundary's (d=2): B_2D(a) = a B_1D(a).
- B_2D: 17.82 (a=1), 14.19 (1.19), 11.63 (4/3). Matter ratio 9.8e-12 vs 1.5e-10 -> 15x too little. L1 FAIL (just outside x10), L2 FAIL.
- Pattern: crossing geometry 1D -> 1.4x low, 2D -> 15x low, 3D -> 157x low (roughly x10 per dimension). Not tuning d.
- Status of the cavitation route: right kind of mechanism; with the boundary-layer geometry it is ~15x short. Open refinements (not done): the layer's own stretch may exceed the bulk tearing stretch (the layer is empty of balancing medium), and the one-grain core / a^(d-1) rule are simple.

## v164 (2026-12-08) Tidal (spaghettification) stretching of knots in the boundary atmosphere: T1 PASS, T2 FAIL
- User's idea: knots are stretched as they become 3D, like objects falling into a black hole. Tidal stretch in vacuum is volume-preserving: axial a, sideways a^-1/2 -> B_tidal(a) = B_1D(a)/a.
- Registered 87a7d7f3 before computing (expected overshoot stated). B_tidal: 17.82 (a=1), 10.02 (1.19), 6.54 (4/3).
- Matter ratio 8.3e-10 vs 1.5e-10 -> 5.5x too much (eta ~3.4e-9 vs 6.1e-10). T1 PASS (x10), T2 FAIL (x3).
- LOOK-ELSEWHERE (must travel with this result): four crossing geometries tried tonight (v161 1D 1.4x low, v162 3D 157x low, v163 2D 15x low, v164 tidal 5.5x high), each registered and motivated, but a single x10 pass among four tries is weak evidence.
- What stands: the matter amount is BRACKETED by physically motivated geometries of the boundary layer (2D layer 15x low ... tidal 5.5x high). Deciding the geometry needs a model of the boundary layer itself (time dilation, tidal stretch, thickness from the gyre's own lengths), registered cold. That is the leading open task for problem 4.

## Analysis note after v164 (2026-12-08, unscored): spaghettification throat (user: knots/particles are what spaghettified infall looks like on our side)
- Parent-mass link washes out: crossing happens at the bounce (near-Planck density for any parent mass, v152), so the tidal stretch at the throat is universal -> the picture predicts the same matter ratio for any parent; the observed ratio cannot fix the parent mass.
- Gravity+jiggle EOS (v160) has NO resistance to volume-preserving (tidal) stretch: d2F/da2 at a=1 = -1.5 C (unstable; gravity gives no shear rigidity). Twisted knots also lower their energy when stretched. So spaghettification has no natural stopping point in the current soup.
- INCONSISTENCY FLAGGED in v164: it used the isotropic tearing stretch (4/3) as the stopping point for a tidal stretch, which has no such stop. v164's 5.5x should be read as "tidal geometry with an isotropic stop", not a self-consistent result.
- Needed next: a source of shear rigidity in the gyre (candidates: lattice-like EM sea of v102; structure of the 2D code layer), then the tidal stopping stretch from it, registered cold.

## v165 (2026-12-08) One-grain thickness limit on spaghettified strands (reversal picture): FAIL
- Registered 177acf60 (overshoot disclosed in advance). Strand can't be thinner than one grain -> uniaxial stretch -> B = B_1D(a); gravity+jiggle tearing along one direction -> a_sp = 2; v161-style relaxation.
- a(s): 2.000 (s=0), 1.519 (0.1), 1.172 (0.5). Matter ratio 1.1e-7 vs 1.5e-10 -> 743x too much. U1 FAIL, U2 FAIL.
- Tonight's bracket by crossing geometry and stop: 3D isotropic 157x low; 2D layer 15x low; 1D isotropic-stop 1.4x low; tidal with isotropic stop 5.5x high (inconsistent stop); uniaxial one-grain stop 743x high. The answer depends steeply (exponentially) on the stretch geometry and stopping point; none is yet fixed by the gyre in a self-consistent way. Missing ingredient unchanged: shear rigidity / a self-consistent stopping stretch.
- Session: another failure in a string (v162 F, v163 F, v164 partial+inconsistent, v165 F); recommended stop.

## Exploratory, UNSCORED (2026-12-08): two-lattice "levitation" (user: strand held between the 2D code layer and the EM sea lattice, like a diamagnetic frog between magnets)
- Mechanism: commensurate pinning (Frenkel-Kontorova-type) between two lattices sets a definite, stable stopping stretch = ratio of their spacings, and gives the missing restoring force.
- Pairing (straightest grain-to-grain path, equal bond length in both): square code layer 1 bond; diamond (EM sea, v102) zigzag chain advances sqrt(2/3) per grain -> stopping stretch sqrt(3/2) = 1.2247.
- NOT A COLD TEST: while choosing the pairing I could see roughly what it gives. Not registered; recorded as exploratory only.
- Held at that stretch (uniaxial, 1D barrier, no relaxation): B = 11.08 -> matter ~3.5x too much. Same stretch with other geometries (computed): 2D-layer rule a*B1 -> 3.4x too little; 3D isotropic -> 70x too little; tidal -> 27x too much. Strong geometry dependence persists.
- To make it a real test next session: derive which distance the strand couples to in each lattice and the crossing geometry from first principles, and find a SECOND, independent consequence of the sqrt(3/2) stretch that can be checked cold.

## Disclosed curiosity (2026-12-08, NOT scored): with strands stretched by sqrt(3/2) in the 2D layer, v156's generic knot spans 25*1.2247 = 30.6 links -> fit fraction 2^-29.6 = 1.2e-9, close to the parent-spin target 1.1e-9. Seen before any registration; matter-related, so not independent. Recorded only.

## v166 (2026-12-08) Release of a stretched strand into the diamond spacing (user: immediate, like a droplet letting go): PASS
- Registered d7661907 before building. Static knot at code-layer stretch sqrt(3/2), released into a=1; edge sponge.
- R1 PASS: energy released 1.392 vs 1.536 predicted from statics (ratio 0.906; energy conserved to 0.02%).
- R2 PASS: knot reaches its relaxed width (52 links) at t_form = 0.6 vs limit 2W/c = 23 (~40x faster than a wave crossing): formation is essentially immediate.
- R3 PASS: max link twist 0.56 << pi: no unwinding.
- Meaning: the "emerge stretched, relax at once into a compact knot" step (user's reversal + droplet picture) is self-consistent in the chain model. Internal consistency check, not contact with observation.

## v167 (2026-12-08) Rough N_eff from knot-formation splash, if neutrino-like (user: could the splash radiation be neutrinos?)
- Lead (recorded): neutrinos in the gyre would be light, uncharged KNOTS (spin-1/2 needs a knot; a plain splash ripple is boson-like), possibly produced by formation splashes. Observable handle: N_eff (extra invisible radiation).
- Registered 9a70d301. Assumptions: splash 1.9% per knot (v166), 4.1 knots/photon at formation (v103), M = T_f, splash decouples at once, standard g* history.
- Result: Delta N_eff ~ 0.08. N1 PASS (allowed: Planck N_eff ~2.99 +- 0.17). Above ~0.06, i.e. potentially within reach of CMB-S4 (sigma ~0.03).
- Caveats: order-of-magnitude only (factors of a few from M/T_f, knot count, re-formation cycles, whether splash decouples or thermalises; if it thermalises before ~1 MeV it leaves no trace). Not a firm prediction; a possible future observational handle.

## v168 (2026-12-08) Headfirst "dive" release (release sweeps along the strand): FAIL (H1, H2), H3 PASS
- Registered a49b38a4. Front speeds 2 (subsonic) and 20 (supersonic), c = 4.52.
- Slow front: splash 96% behind, 4% ahead. Fast front: 28% behind, 72% ahead. My Mach-type prediction (fast -> behind) was backwards. H1 FAIL, H2 FAIL.
- H3 PASS: knot forms at width 52 both speeds; max link twist 0.61 / 0.57 (no unwinding). Total splash 1.11 / 1.07 (cf. 1.39 for instant release).
- Unscored reading: the splash comes from the knot core snapping into shape, not from the front. Slow entry: core adjusts gradually and energy leaks back into the relaxed region (stretched region ahead has slower waves). Fast entry: near-instant release, core throws energy forward. The user's pool picture (splash back up the entry path) matches the SLOW entry.

## v169 (2026-12-08) Two-lattice pinning (user's frog-levitation picture): FAIL (P1), P2 PASS, P3 PASS
- Registered de384d89. Strand (80 grains, springs K = 20.46) on two equal-strength substrates (A = U = 1): code period 1, diamond zigzag period sqrt(2/3); natural length l0 swept 0.70-1.15.
- Locking is strong: only 15% of strands follow their own length (P3 PASS). Locked at sqrt(2/3): 22% (P2 PASS). Near 1.0 the strand settles at 0.99 or 1.025, not within 0.01 of 1.0 (P1 FAIL, 7%).
- Unscored: a devil's staircase of many locked spacings (0.785, 0.815, 0.825, 0.858, 0.869, 0.899, 0.91, 0.939, 0.95, 0.973, 0.985, 0.99, 1.025, ...), clustering near the diamond and code spacings. Minimiser results are somewhat noisy in l0 (multi-start local search).
- Reading: two lattices do pin a strand into locked states (mechanism real), but geometry alone does not single out the sqrt(3/2) stop; the stopping stretch would depend on the strand's natural length. The exploratory sqrt(3/2) pairing is not supported as unique.

## v170 (2026-12-08) N_eff with the model's own knot mass/temperature (M/T = 73.45): FAIL - supersedes v167's estimate
- Registered d6ffd570 (expected outcome disclosed: simple scaling of v167).
- Splash energy at formation = 2.1x the radiation; Delta N_eff ~ 6.0 vs Planck allowance of a few tenths. Z1 FAIL.
- Allowed only if <= 0.2 knots per photon form (vs Kibble-Zurek 4.1), or if the splash re-thermalises before neutrino decoupling (then no N_eff trace).
- Consequence: v167's Delta N_eff ~0.08 relied on M = T_f, which the model does not support. The formation splash cannot be a decoupled neutrino-like species in this model at the KZ knot count. "Neutrinos as light uncharged knots" remains a lead, but not via this splash route.

## v171 (2026-12-08) The knot's clock versus stretch (user: stretching stops when time begins / the knot's clock starts): FAIL
- Registered ae4cbed4. Hessian of the relaxed 720-deg knot at a = 1.0-1.5: NO localized internal mode inside the gap at any stretch; only the 2 near-zero sliding modes of the two twists (sine-Gordon kinks have no internal shape mode). M1 FAIL, M2 FAIL.
- Unscored: the de Broglie clock (rate = rest energy / hbar, v122) changes by only 0.8% over a = 1.0-1.5 (rest energy 71.92 -> 71.31; the kink energy ~ 8 sqrt(KU) is nearly stretch-invariant).
- Reading: the knot's clock is almost insensitive to stretch, so "the clock starts" cannot by itself select a stopping STRETCH. It can still define a stopping TIME (when the clock rate first exceeds the expansion rate, omega = H), which is the same kind of condition as the v151 washout. The stretch at that time would have to come from the bubble/boundary dynamics.

## v172 (2026-12-08) Boundary layer stretches like a balloon skin (user: 2D circular stretching, not radial): S1 PASS, S2 PASS - weak evidence (7th variant)
- Registered faf92109 (direction of result disclosed in advance; value not computed).
- Skin geometry (stretch a in both surface directions, thickness fixed) gives B_skin = a B_1D(a) - the same rule as v163's 2D layer, now independently motivated.
- 2D skin tearing point from the v160 jiggle-vs-gravity balance with d = 2: a_sp = 3/2. Relaxation as v161 (d = 2 branch): a = 1.500, 1.279 (s=0.1), 1.098 (s=0.5); B at tear 8.82.
- Matter ratio 6.7e-11 vs 1.5e-10 -> 2.2x too little (eta ~2.7e-10 vs 6.1e-10). S1 PASS (x10), S2 PASS (x3).
- LOOK-ELSEWHERE (must travel with this result): 7th stretch/geometry variant tonight (v161 1D 1.4x low; v162 3D 157x low; v163 2D 15x low; v164 tidal 5.5x high (inconsistent stop); v165 one-grain 743x high; exploratory two-lattice; v172 skin 2.2x low). Points in favour: barrier rule independently agrees with v163; tearing point from the same balance as v160, no adjustment. Points against: the d=2/biaxial choice was made tonight after many tries; one-grain core and simple grain gravity remain. Needs an independent cold check (e.g. a second consequence of the skin picture) before being taken seriously.

## >>> PRIORITY FOR NEXT SESSION (set 2026-12-08 by user) <<<
Framework principle (user): inside the bubble, physics is exactly the ordinary physics we observe; ALL translation physics
(2D->3D, stretching, knot formation, matter bias) happens only on the boundary surface.
Rule fixed in advance for all future boundary tests: balloon-SKIN geometry (stretch in both surface directions, thickness fixed;
B = a B_1D; skin tearing a_sp = 3/2 from the jiggle-vs-gravity balance). No other geometry variants.
First task: an independent, cold second check of the skin picture (not the matter amount), e.g. the splash released when a knot
relaxes from skin stretch 1.5 into the bulk, or the twist carried across the boundary (link to the alpha/2 birefringence).
Context: v172 (skin) gave matter 2.2x too little but was the 7th variant tonight (look-elsewhere); the principle was stated after it.

## v173 (2026-12-08) Gravity as two linear fields (A compression, B tension); virial source test: FAIL as registered
- Registered 703cf0f8 (gravity2f_predeclared.md); gravity2f.py -> gravity2f.json; post-hoc gravity2f_posthoc.py (unscored).
- Rule: ruler w ~ A^-2, clock ~ B/A, A = 1 + sum GM/2c^2r, B = 1 - same. G1 PASS (reproduces isotropic Schwarzschild:
  gamma 1.0002, beta 0.9999, product factor 0.98616 at 3 r_s; masses add). Reverse-engineered: re-derivation, not evidence.
- V1 FAIL: relaxed 720-deg knot |E_grad - E_pot|/E = 1.30% (limit 1%). V2 FAIL: stretched a = 1.5: 3.20%.
- Post-hoc (unscored): mismatch x width^2 = 0.267, 0.267, 0.267, 0.238 for widths 4.5, 4.5 (longer chain), 9, 18 grains:
  a graininess effect ~0.27 (a/w)^2, independent of chain length. Real electron ~2e-45, proton ~6e-39 (MICROSCOPE 1e-15).
- Diagnosis: protocol flaw (1% tolerance too tight for a 4.5-grain toy knot); physics consistent. Pause section in
  problems/paper_batch_2026-12-08.md.

## v174 (2026-12-08) Moving and bound knots source gravity correctly: PASS (resolves v173 via fix 2; K1 width)
- Registered d891bcab (equalsource_predeclared.md); equalsource.py -> equalsource.json. K = 81.84 (w = 9.05 grains).
- B1 PASS: breather Omega = 0.5 (binding 13.4%): time-averaged stress/energy = -0.14% (< 1%; alternative 13.4%).
- M1 PASS: knot at v = 0.5c: stress/energy 0.2531 (0.25 +/- 0.01). M2 PASS: width ratio 0.862 vs 1/gamma 0.866 (-0.4%).
- Cross-check: resting knot stress/energy 0.31% = graininess law 0.27/w^2 (v173 post-hoc), now confirmed independently.
- Gravity thread closed: two-field rule (reverse-engineered GR) + gyre knots source it correctly in 1D. Parked items in open_problems SG1.

## v175 (2026-12-08) Skin release splash (B1 independent check): PARTIAL (leaning fail)
- Registered b4e9e4c5 (skinrelease_predeclared.md; Derrick estimate 8.3% disclosed before running). skinrelease.py -> skinrelease.json.
- Skin profile (links K, sites U a^2, a = 1.5) released into the bulk: splash 5.92 of 71.92 = 8.23% (S2 static estimate 6.28, ratio 0.94 PASS; S3 no unwinding PASS).
- Verdict by registered band: PARTIAL (6% < f <= 9.7%). Dilution of the matter ratio by post-bias splash entropy:
  4.1 knots/photon (the count the v158-v172 chain itself used) -> 5.7x, v172 becomes 12.5x too little (outside S1 factor 10);
  2.47 (v115) -> 4.1x, 9.0x too little (just inside).
- The skin picture's matter result does not survive its own splash under its own knot count. Pause in problems/B1_brainstorm.md.

## v176 (2026-12-09) Pinch-off from the skin (B1 variant 2 of 3): PARTIAL
- Registered bd832cbd (pinchoff_predeclared.md); pinchoff.py -> pinchoff.json; post-hoc pinchoff_posthoc.py (unscored).
- Left half stays skin (boundary), right half ramps skin -> bulk over T_p. Registered T_p = 0.32 (Rayleigh-Plateau time
  for a one-grain thread): bulk 7.41% of rest energy, boundary 0.55%. PARTIAL (6-10% band). Knot stays tied (P2 pass).
- The boundary takes almost nothing: radiation below the skin's higher gap reflects into the bulk.
- Post-hoc: f_bulk = 7.52% (sudden), 7.24% (0.5), 6.46% (1), 5.32% (1.5), 4.02% (2), 1.71% (3), 0.29% (5). Slow (adiabatic)
  pinch-off returns the excess to the medium as work; threshold ~1.3 knot light-crossing times.
- Reading: the splash question reduces to the pinch-off speed. The RP estimate (0.32) assumes an inviscid fluid thread.

## v177 (2026-12-09) Pinch-off at the bubble's expansion rate (B1 variant 3 of 3): PASS (weak, not blind)
- User principle 6. Registered 1673b699 (pinchoff3_predeclared.md); pinchoff3.py -> pinchoff3.json.
- T_p = ln(1.5)/H = 22.7 t_P = 2.51 knot crossing times. Bulk 2.74%, boundary 0.05%; knot tied. PASS (<= 6%).
- Matter after splash dilution: 2.86x (4.1 knots/photon) -> v172 becomes 6.3x too little; 4.8x at 2.47.
- B1 CLOSED (budget spent): skin picture survives its own release splash if pinch-off follows the expansion; problem 4
  stands at ~6x too little (weak: many variants, last steps not blind).

## v178 (2026-12-09) PR1 strand breakup (variant 1 of 3): FAIL
- Registered 16335c3b (pinchrule_predeclared.md) + amendments 2aea67ec (model) and 0395d99b (tube details), all before code.
- Validation (allowed): first integrator lost 35% of energy without damping -> replaced by constrained velocity Verlet
  (drift 0.8% over 2000 steps); untwisted tube collapses (38145 -> ~1000) as expected.
- Registered runs (pinchrule.py run -> pinchrule.json): d = 3, 4, 5: excess energy 36852 / 40063 / 46808 -> 0.8 / 1.0 / 0.9.
  Every tube collapsed and unwound; no beading. Q1 FAIL.
- Diagnosis: missing ingredient. With only gradient and easy-axis terms, twisted textures shrink to nothing (Derrick);
  the axial twist does not hold the tube. A liquid-like throat (principle 7) needs a conserved content the field lacks.

## >>> PRIORITY FOR NEXT SESSION (set 2026-12-09 by user) <<<
S3D: find a soup-native stabilizer for 3D knots (one-bit floor, zero-point pressure, or a Faddeev-Skyrme term fixed by an
existing gyre number); paper brainstorm first (METHOD.md). It unblocks A1 (shedding from a mother knot), any revival of
the pinch-off coincidence, and R1 (light in 3D). PR1 closed; B1 and gravity closed. See problems/open_problems.yaml.

## v179 (2026-12-09) S3D check, the gyre's light as stabilizer (variant 1 of 3): FAIL
- Registered 310d38ca (knot/s3d_predeclared.md); knot/s3d.py -> s3d_V.json (validation), s3d_R.json (registered).
- Disclosed code change during validation (allowed): L-BFGS jumped across topology in one step -> replaced by small-step Adam.
- V (no gap) and R (gap U = 1): starting Hopf charge only -0.74 (under-resolved at 4.5 grains), then the knot unwound
  (charge -> 0, energy -> ~0). Q1 FAIL; Q2/Q3 not meaningful.
- Post-hoc (unscored, s3d_posthoc.py): rms 9 grains on 57^3 with the gap: start charge -0.93, unwound by step 750.
  A no-gap rerun at 9 grains was cut off by a timeout (no result).
- Reading: the continuum mechanism (light balances stiffness) is established (knot.py, 4 Dec, fine grid), but knots only a
  few grains wide cannot keep their topology on the grain lattice. Real particles are ~1e19-1e22 grains wide, so the
  4.52-grain toy width is the problem, not the stabilizer.

## v180 (2026-12-09) S3D variant 2, resolved-size knot: FAIL
- Registered 5756b88f (knot/s3d2_predeclared.md); knot/s3d2.py -> s3d2_R.json. c4/c2 = 130.6 (pure-model rms 16), 65^3, gap U = 1.
- Start: charge 0.976, rms 19, but gap energy 61,862 is the largest term. The gap squeezes the knot (rms 10.5 at step 250,
  7.1 at 500) and it unwinds at ~7 grains (charge 0.001 at step 500); energy -> 2.4 by step 1750. Run stopped there
  (disclosed: the 8000-step limit was not reached, but the knot cannot re-tie).
- Reading: in 3D the gyre's gap crushes knots toward its own length sqrt(c2/U) ~ 3 grains; light balances the gap only at
  size ~(c4 c2 / U)^(1/4) ~ 6 grains. Knots many grains wide need light >> gap, i.e. the same hierarchy as particle sizes.

## v181 (2026-12-09) Does the 2D layer produce the hierarchy? (R4 derivation, variant 1 of 3): FAIL
- Layer v1 (LAYER_MODEL.md): spin 1 per grain (user; flagged, chosen after a glimpse), honeycomb (user), half-swap
  exchange J = (pi/4) E_grain (Claude, delegated). Registered 0d6cdbc6 (hierarchy_predeclared.md); hierarchy.py -> hierarchy.json.
- rho_s = 0.49 J (spin-wave-scaled from QMC), c = 2.6 J a, T = E_grain/2 pi: exponent 15.2, xi ~ 1e6 grains (band 1e5.3-1e6.8)
  vs 1e18.8-1e22.1 needed. FAIL. A natural, large hierarchy (a million), but ~13-16 orders short.

## v182 (2026-12-09) Layer hierarchy at the knot-setting temperature (R4 variant 2 of 3): FAIL
- Registered fa0330c2 (hierarchy2_predeclared.md; temperature chosen after v181, flagged; probable fail disclosed).
- T/E_grain = 0.064: exponent 37.8, xi ~ 1e15.9 grains (band 1e14.2-1e17.6) vs 1e18.8-1e22.1. FAIL (~20x short at the band edge).

## v183-v190 (2026-12-09, afternoon; v186 onward run by Claude under the user's delegation)
- v183 (r4_derive23_predeclared.md, 2a711ad7): L^3 = a^2 R from 2D-to-3D bit counting (Ng-van Dam foam, C15). Weak PASS (form, not number).
- Shell-wave knot candidate (problems/shell_waves_candidate.md): random handedness cannot make the matter excess (paper);
  v184 (e7e8dcdc) one twist for CMB rotation + matter excess FAIL; v185 (17d7f197) power link FAIL (symmetry forbids beta^4).
- v186 (d2764d48) knot count, 8-wavelength box: 0 knots / 437 loops, size ~0.36 wavelengths, no handedness. FAIL.
- v187 (34599d96) 16-wavelength box + linking: 1 trefoil / ~4,700 loops, no handedness signal. FAIL. Candidate PARKED.
- v188 (8f70b235) R4 audit: LEP electron radius < 2.8e-19 m excludes Compton-size electron knots; target = proton (10^19.4);
  counting rule fits with c = 0.15; densest packing 1.7e45/m^3 vs neutron-star cores 1.3e45. PARTIAL. Earlier claims audited: no verdict changes.
- v189 (86741e6d) spin-1/2 with three-state grains: allowed (Hopf FR quantisation; honeycomb sublattice Dirac). PASS (conditions noted).
- v190 (cbb4deca) gap-window fifth-force check: natural ripples excluded except ~1 fm = pions; S^2 has 2 modes vs 3 pions. FAIL.
  PROPOSED: S^3 Skyrme baryons (C16); hierarchy = QCD running (C17), alpha_s ~ 1/49 at grain scale. Needs user sign-off.
- Review: problems/REVIEW_2026-12-09.md.
- 17:20 user: "go with your intuition" -> Skyrme upgrade ADOPTED (CORE_MODEL v2), R4 CLOSED as consistent (QCD running, alpha_s ~ 1/49 input).
- v191 (fa247680) electron core = electroweak-scale soliton: size marginal vs LEP, excitation 775 GeV vs ~5.6 TeV FAIL; needs e ~1.9x (problems/R1R2_electron.md).
- v192 (a15ace03) electron candidate C: passes experiments as the SM electron but fails the 2D->3+1D dimension check; leptons = ordinary
  fields (principle 1); new open problem D1 (layer -> bulk particle map), which affects every 'from the layer' claim.
- v193 (D1): AdS4/CFT3 does the spinor count, no dS dictionary; domain-wall reverse fails; lattice LV must be suppressed 1e4-1e6.
  Adopted: layer = counting, particles = ordinary bulk physics; v143/v145/v146 re-read as consistent, not derived.
- v194 (f71fc8e2) density limit 10.5 n0 vs heaviest neutron-star core 5.5 (+1.1) n0: PASS (1.6x margin), not sharp (8x between radius/diameter readings).
- v195 (838703bc) acceleration.py: DESI CPL extrapolated ends acceleration at a ~1.39; counting rule needs w -> -1 exactly. TENSION.
- v196 (ea530d1d) derive c: natural factors give cells 2.4-3.9 fm and max density 0.11 n0 (below nuclei). FAIL. Counting rule demoted
  to an order-of-magnitude coincidence; density prediction withdrawn; C15 soup_grade 0.
- v197 (9011dab7) birefringence: beta = alpha/2 = 0.209 deg from one twist winding (c_gamma = 1): PASS, 1.2 sigma; prior art (axion domain walls).
- v198 (onewinding) closed 2 pi twist wall around us gives one crossing everywhere; ultralight twist mass needed; reionization rotation 0 or 0.209 deg. PARTIAL.
- v199 (f5fa6e0d) Koide from three-state grains + sqrt-SWAP: Q 0.666664 +- 0.000005 (0.4 sigma), weak pass; quarks fail; LAYER_MODEL gate label fixed.
- v200 (39ed71db) neutrinos: plain Koide rule has no solution (FAIL); sign-flip variant gives NO, sum 0.0591 eV (prior art, weak).
- v201 (736e8074) alpha from topology: 4 pi vs needed 105.9 FAIL; 0.303 target was circular. Alpha stays an input.
- v202 (7b7f6ca0) Koide phase: no gate/lattice phase gives 2/9 (natural phases are multiples of pi). FAIL; three-generations thread closed.
- v203 (21f60557) wall: grain-scale twist too heavy (ZKO) FAIL; needs f < 1e16 GeV, m ~ H0, one late wall; reionization rotation = 0.209 deg.
- v204 (a6625612) twist mode: quintessence twist viable (f ~ 4e16-3e17 GeV links DE roll and beta); two rival readings (late wall vs quintessence).
- v205 (fe7f6e7b) readingB.py: periodic quintessence twist gives beta <= 0.022 deg with c_gamma = 1 (FAIL); reading A stands.
- v206 (9b8e4999) low-energy twist mode: no gyre mechanism fixes f and m (FAIL); alpha/2 prediction unaffected.
- v207 (r5) Lorentz: rest-frame grain medium fails (Collins et al.); grains = random spacetime events (causal sets, C19); C13 demoted; PPN check owed.
- v208 (ppn) two-field gravity fails preferred-frame tests without flow; with flow = GR 3+1 / river model (C20).
- v209 (layerlinks) layer = causal links across horizons: area law + no lattice LV, but loses Koide basis. Fork L vs H left to the user.
- v210 (337a8205) logdrift.py: matter-sourced twist drift (reading C): R = 0.30 reion/CMB vs 1 for reading A; f < 1.25e16 GeV under Cassini.
- v211 (d9e28623) reading C survives EP (beta < 7e-7, f < 2.6e12 GeV) and CP (EDM ~1e-56) checks.
- v212 (handedness) puzzle dissolved (net handedness = baryons after annihilation); chiral-medium alternative recorded.
- v213 (d9d841fb) translation via links: Lambda ~ V^-1/2 = 4.0e-122 vs 2.9e-122 (Sorkin prior art; reconnects information-universe idea).
- v214 (a2cafd6d) RvsLambda.py: reading C's R = 0.30 robust to everpresent-style dark-energy noise (0.29-0.32 at eps 0.03).
- v215 (ec06af18) bit budget: 1/13 used; bridge settles Lambda; framing only, no current test.
- v216 (b8dbd7a7) early.py: FAIL. Literal +-1 grain noise gives early dark-energy fraction rms 2.73 alpha; 0/4000 histories survive at alpha 1 or 0.72; bridge no rescue; quiet early needs alpha <= 0.05 -> today's DE ~10x too small. Variants (budget 3): ZAS model, horizon-links noise, positive-only.
- v217 (54679530) hlinks.py: FAIL. Sqrt-noise on horizon links off by 1e60; full count = holographic DE (c=1): early quiet PASS (1.2e-4 at z=1090) but w0=-0.91, wa=+0.44 vs DESI wa<0 (5.7 sigma vs DESY5); wa>0 for all c. Variants used 2/3.
- Dark-energy line CLOSED after paper hunt (no gyre mechanism quiet early AND wa<0; Lambda is an input; 1 variant held for DESI DR3). See problems/translation_links.md.
- v218 (788930a0) forkbh.py: PARTIAL. Gyre H predicts BH area step alpha = 4 ln 3 = 4.394 (= Hod's QNM number); LIGO-Virgo 15.6 +20.5 -13.3 consistent; gyre L predicts no ladder. Fork now decided by future ringdown data (few-% alpha).
  Caveat (lit. update): Coates-Volkel-Kokkotas 2022 say BM lines wash out in mergers; ringdown may not decide the fork.
- v219 (fbd74041) readAC: LiteBIRD sigma(delta_beta) ~0.05 deg separates reading A (0) from C (-0.7 beta_rec) at 2.9-3.9 sigma. New ACT fit 0.204 +- 0.058 vs 0.209 (0.09 sigma).
- Audit 2026-12-09: fork parked (tidal heating, LVK -13<H0<20); K1 done (v122); DE1, LH1 added to map; R3 literature map C21 (doubling not escaped by either branch); orphaned ever2 runs = ZAS model 2, best BAO chi2 146+ for 13 pts (unverified lead).
- v220 (ef9af4d6) zas.py/zas_par.py: FAIL. ZAS model 2 best of 4000: chi2 2251.0 vs LCDM 1402.1 (+849); reproduces orphan run exactly. DE1 closed (3/3 variants). Data restore: code/fetch_data.sh.
- v221 (1e67f8ee) anisoC: FAIL. Reading C's sky-varying rotation tracks the potential, not density: A_CB ~ 3-4e-12 vs SPT-3G < 0.027. Shared kill condition for A and C: any detected anisotropic rotation.
- v222 (00496da5) radioA: PASS (consistency). Radio jets 0.2 +- 1.0 / 0.4 +- 0.9 deg vs 0.209. Need ~4e5 sources beyond the wall (3 sigma) and ~6e5 to separate A from C at z ~ 2; complementary to LiteBIRD.
- C22 (connection, no claim): the number three - three-state grains give Koide 2/3 (v199) and area step 4 ln 3 (v218) in branch H; Hod/Dreyer prior art (contested). Bookkeeping: branch H needs a = 2 sqrt(ln 3) l_P = 2.096 l_P for exact S = A/4 (LAYER_MODEL item 1).
- DECISION (user, 2026-12-09 21:08): fork LH1 -> gyre H (three-state honeycomb horizon layer). L archived as fallback, revived if LISA/ET exclude the 4 ln 3 step.
- v223 (797cb42f) leak: PASS under F3. H's honeycomb cannot reach bulk particles (no layer terms in bulk dispersion), area ladder boost-compatible (Rovelli-Speziale; dissent noted), orientation residual 3e-40. Cost: v189 S2 Dirac route unavailable while F3 holds.
- v224 (e398f065) chiral: PARTIAL. Gyre H chirality via symmetric mass generation in the discrete bulk: needs all anomalies cancelled; with exact Spin-Z4, 16 Weyl per generation => a right-handed neutrino per generation (or topological sector); mirror sector gapped at grain scale. See problems/R3_chirality.md.
- v225 (234ea3c1) bhorigin: PASS (consistent). Black-hole (torsion) bounce origin of the bubble fits CORE_MODEL v3: v152's target obsolete, bounce 0.81 T_P, published n_s/r viable (Desai-Poplawski 2016). Gaztanaga closed-curvature version 2.1+ sigma off DESI. See problems/bh_origin.md.
- v226 (99b794ec) quarkkoide: FAIL. Quark triplets miss Koide 2/3 ((u,c,t) 0.85-0.89, (d,s,b) 0.73-0.75); only (c,b,t) 0.669 in mixed scheme, gone at M_Z; chance of one near-hit 37%. Koide lead stays leptons-only.
- v227 (4322a910) parentlam: FAIL as predictor - Lambda<->parent mass is an identity (M_parent = 1.1e53 kg = M_Hubble/sqrt(Omega_L)); = Gaztanaga's r_S = sqrt(3/Lambda).
- v228 (0d386126) inherit: FAIL - inheritance with any mutation implies Smolin selection; CNS neutron-star bound strained (J0740 2.08, J0952 2.35 M_sun). 'Dials inherited, grid fixed' kept as open hypothesis in CORE_MODEL V3 (also added: quark line, big-picture paragraph).
- v229 (b88c35e2) qutrit: PASS. Branch H's three-state ledger reproduces the v127-v130 storage results: [[3,1,2]]_3 erasure, CGLMP 2.8729 patch-locally, link = ln 3, RT on AME(4,3) chain (56/56), no-signalling. Two pre-result CGLMP code fixes disclosed.
- v230 (54fd06c6) winding: PARTIAL. One winding not derived: spatial walls give patchy ~20 deg skies (FAIL), boundary topology gives zero (FAIL); a global temporal slip by 2 pi (reading A') is isotropic and cheap (1e-4 of critical) but its step count is free. Candidate trigger to test: matter-Lambda equality.
- v231 (b44bb3af) light3d: PARTIAL (physics passes). Twist-only (MacCullagh) 3D medium: two transverse modes at one speed, no compression wave, pulses at 0.998 c; grain dispersion E_QG2 >= 1.65 E_Pl vs LHAASO 6e-8. E2 failed only by tolerance (fp noise). Force-sign bug fixed pre-judgement (disclosed). See problems/R1_light.md.
- v232 (1476b7e0) sign2: PASS (consistency). Convention-free chain: amplified helicity = slowed helicity (L1), slower positive helicity -> clockwise (L2), matter needs positive hypermagnetic helicity (L3, Kamada-Long), same-sense release (L4, gyre). Sign rests on L4 (chosen after data). Intergalactic helicity sign: no measurement (2014 left-handed hint was a fluctuation, Kachelriess-Martinez 2020); sign thread closed.
- v233 prediction sheet (problems/predictions_0209.md, hashed copy code/predictions_0209_registered.md): everything 0.209 deg implies - number, three-way LiteBIRD/radio decision (A'-late 1, A'-early 0, C 0.30) with mass m ~ H(z_step), not-SU(2)/not-gluon exclusions, no anisotropy, sign ties; leads: charge quantization (theta periodicity), slip trigger, no compression stiffness.
- v234 defects: PARTIAL - lead real. Continuum twist medium can't quantize charge (FAIL); compact U(1) does (standard); Z3 links need a Villain form; quantum spin ice = working model (ice rule = Gauss law, charges = defects, monopoles, theta). Costs: lattice Lorentz, alpha large, needs bulk grains with internal states. See problems/R2_charge.md.
- R2 feasibility survey: EM on causal sets formulable (Sverdlov 2008); emergent light survives disorder (Savary-Balents); ice-rule on random events giving Lorentz-invariant compact U(1) = not built anywhere. Next: classical toy on a random Delaunay graph.

- v235 randlight: PASS (after disclosed amendment: walled box -> periodic box, flat tets). Angle links on random 3D points: gauge modes free, light modes 12/24/16 at the right speeds, error 1.05% -> 0.33%, monopoles integer and conserved. Limits: spatial only, classical, no ice rule. See problems/R2_charge.md.
- v236 icerule: PASS. Three-state ice flows on 8000 random points: two states impossible (49.7% odd-degree grains), Coulomb phase (L/T 1.6e-5, flat T), defects deconfined with Coulomb-law weight (R^2 0.95 vs 0.72 exponential). Classical only. See problems/R2_charge.md.
- v237 ringex: PASS. Unweighted curl-curl on random Delaunay graphs (2000, 6000): shells 12/24/16 exact, ratios 1.406/1.709 vs 1.414/1.732, spread 2.5%->1.6%, c = 0.557 sqrt(UK) per spacing. Harmonic level; alpha free. See problems/R2_charge.md.
- v238 stlight: FAILED as designed (S1, S2; S3 pass). Causal-set d'Alembertian on sprinkled past cone: results depend on depth T, boosted waves off (0.10+0.44i vs 0.057). Region cut-off + noise; no relativity verdict. Next: exact Poisson-mean kernel. See problems/R1_light.md.
- v238b FAILED (E2; E3 confirms diagnosis), v238c FAILED (stability 1.34%; pre-reg sign error; post hoc 6e-7), v238d PASSED at new parameters: averaged causal-set wave response = invariant function of q^2 to 5e-7; limits agree across frames < 0.5%. Open: per-sprinkling noise, ice rule on events. See problems/R1_light.md.
- v239 stnoise: PARTIAL. Noise ~ eps^1.45 (N1 pass), ~ T^0.48 (N2 fail; predicted T^1). Required smoothing: 2.3e-23 m (500 nm), 1.2e-20 m (1 m radio); no kill (line 1e-19 m). Post hoc: km radio ~2e-19 m. See problems/R1_light.md.
- v240 tri: FAILED (T2). Triangle holonomy action averaged over events: positive weights diverge (T1, as predicted); scalar BD weight on n(x,z) also diverges with E/B = +1 (energy-like). Next: derive cancelling weights. See problems/R2_events_scope.md.
- v241 tri3: FAILED numerically (R0 pass: derivation structure 1:2:6:24). v241b tri4: PASSED - exact 1D form; derived P* gives finite, E/B = -1 (1e-10), limit 10/pi; BD weight diverges. Disclosed: v240 grid bug, fixed in tri2.py. See problems/R2_events_scope.md.
- v242 tricount: PASSED. Integer-count weight g(n') exact (1e-41); 2000 sprinklings match exact mean (2.4, 2.1 sigma; post hoc 6000: 0.7, 1.3); sharp-cut mean -> -/+10/pi as T^-2 (ratio -1.013 at T 24). Noise ~20x signal. See problems/R2_events_scope.md.
- v243 triwave: FAILED as graded (W1, W2); W0, W3 pass. Numerical cancellation ~2% and delta not << w at w 0.1. Values at w 0.2, 0.4 near -10/pi (ungraded). Next: analytic boost integration. See problems/R2_events_scope.md.
- v243b triwave2: PASSED. Exact small-w expansion: |T|^2 = 1 - (p1^2 - p1p2 + p2^2)/18; S0 = -10/pi; S2 only log-divergent with P* (steps -7.392/decade), BD delta^-6. Massless photon, Maxwell strength, log running. 80-digit rerun disclosed. See problems/R2_events_scope.md.
- v244 trinoise: PASSED (M1), no kill (M2), light binds (M3). Noise/signal ~ 1.8 eps^2.58 T^3.63; required smoothing 1.8e-25 m (500 nm), 3e-23 m (1 m) vs light 2.3e-23, 1.2e-20 m. Thread complete at toy level.
- v245 nwind: PASSED. n = 1 = minimal rung of beta = k alpha/2 (Reece 2023: E integer for N = 0); ACT picks k = 1 (k = 0, 2 at 3.5, 3.7 sigma). New ladder prediction (alpha/6 ladder if gluons involved). See problems/predictions_0209.md.
- v246 bubble: PASSED (B1 400k/400k lines cross exactly once; B3 onset-z anisotropy median 4). Cost: rate ~8 H0^4; nucleation z ~1.3. See problems/predictions_0209.md.
- v247 destep: FAILED (S1 gain 3.8 < 6.2; S2 sign opposite). DEDE-sign step bounded: D < 0.004/0.023/0.035/0.10/0.18 at z_w 0.8/1.0/1.3/1.6/2.0. A'' kept (needs only twist slip).
- v248 snowglobe: PASSED (not killed; Omega_k = 0.0018 +- 0.0012, open side 1.5 sigma; agrees with DESI+CMB). Snowglobe adopted as working picture. See problems/snowglobe.md.
- v249 bounce curvature: FORK. Torsion bounce (Poplawski) -> closed; snowglobe -> open. Data 0.0018 +- 0.0012 lean open; kill lines +-1e-4 at 3 sigma. See problems/snowglobe.md.
- v250 collide: PASSED (not killed). gamma (H_f/H_i)^2 < 38; Planck-density child gives gamma < 7e-8. Collisions tied to open curvature.
- v251 hde: FAILED/EXCLUDED. Li holographic DE: delta chi2 +44 vs LCDM (best c 0.72); profile confirms; wrong-way w crossing. Horizon-DE closed (noise and smooth).
- v252 drain: constraints. No mass drain (GW250114; A0620-00 |Mdot|/M < 1.6e-8/yr). Picture keeps information-only drain.
- v253 ccbh: INCONCLUSIVE/leaning favourable. k=3: dchi2 -2.4; best k 2.85: -5.9; k pinned near 3. Next: published k limits.
- v254 untie: FAILED U1. Stellar BHs: LVK k<2.1 (2 sigma), k=3 ~3.7 sigma tension; Gaia BH1/2 70-77%; NGC 3201. Escapes ad hoc. v253 undermined.
- v255 balance: no testable deviation. Ledger corrections ~ (H l_P)^2 = 1.4e-122; three-state factor absorbed in G; curvature standard; drain rule absent.
- v256 wall: PASSED. ZKO sigma <= (1.06 MeV)^3; f <= 7.0e15 GeV for m = H(1.3); g = 1.7e-19/GeV. Possible CMB large-angle imprint near f_max.
- v257 radioB: forecast. A'' vs A' needs N_3 ~ 6e7 (IQR 2e7-1.8e8), f_mis 0.7%; impractical. Radio tests step vs no step only.
- v258 wallcmb: FAILED P1 (axial m=0 vs planar anomalies), P2 negative. 0.209 thread complete short of new data.
- v259 smooth: no Gyre scale in window [5e-20, 1e-19] m (LOFAR 30 m vs colliders); closest (l_P^3 R_H)^(1/4) = 2.8e-20. Next: coarse-grained noise.
- v260 coarse: window-averaged noise ~ N^-0.470+-0.012 (G1-G4 pass); l_k >= ~1e-31 m; v259 tension was a per-event artifact. Next: what sets l_k (open), or alpha.
- v261 alpha2: alpha = 12.5 eps^3/beta; natural beta -> l_k 1.5-2.2 grains vs allowed >= 1e-31 m: FAIL. Next: induced coupling (beta -> 0, stiffness from matter).
- v262 induced: 1/alpha(Lambda)=0 needs Lambda 1.7e41 GeV (hypercharge), l_k 1e-57 m: FAIL. Alpha thread closed; alpha is an input.
- v263 curvfore: kill lines need sigma 3.3e-5 (floor only); open hint real -> Stage IV ~4 sigma, Stage V ~20 sigma; flat -> fork undecidable.
- v264 koidephase: delta(Q exact) = 0.2222220471 +- 4e-10, not 2/9 (450 sigma); no Gyre flux mechanism; m_tau(Q=2/3) 1776.969. Thread closed.
- v265 tidalfore: H absorbs 4-9% of GR tidal heating; LVK 0.09 sigma, 3G one event ~90 sigma, LISA EMRI ~1e3 sigma. Late 2030s.
- v266 numass2: m1 0.36 meV, sum 0.05905+-0.00026 eV; DESI 0.0592 pass (0.15 meV margin); 0.0565 excludes all NO; generic content.
- v267 cosminH: branch H trit cell -> mu 1.269 (window 0.337-1.042), V^1/4 9e21 GeV: FAIL; tension H vs CosMIn, DECIDED: keep H, Lambda an input.
- v268 chiral2 (paper): free-level doublers absent on random events, revived by gauge invariance; overlap blocked (Lorentzian); R3 closed: allowed with v224 bill.
- v269 signflip: signed eigenvalues -> Q = 2/3 exactly; nu fit 1.4e-11 with one negative eigenvalue; windows edge at pi/12 (electron light because delta_e near edge). v200 sign withdrawn.
- v270 linewidth: f_abs 0.06 (a=0) -> 0.28 (0.8) -> 0.70 (0.9) -> 1 (>=0.93); graded bar fails; separations 72 sigma (3G, 0.8), 300 (LISA, 0.9), 0 (0.99). H prediction restated with spin window.
- v271 spincensus: GWTC-4 chi_A peak 0.35, 99th pct 0.92 -> 3G routine; LISA blind under a98, possible if hosts < 2e6 Msun spin slower.
- v272 edge: P(random phase as close to edge as electron) = 7.7%; neutrinos 37%; no mechanism needed, closed.
- v273 quarksign: one-negative patterns give Q 0.82-1.53 (nearest 0.155 off); leptons-only; closed.
- v274 quarkrun: at 1.2e19 GeV Q_u 0.894, Q_d 0.736 (nearest 0.069 off); QCD cancels in Q, only y_t moves ratios; closed.
- v275 qcdde: rho_DE = alpha H: delta chi2 +264 (excluded); +beta H^2 no help; size c ~ 0.1 borderline. Refined Zhitnitsky model: v283.
- v276 chargeq (paper): compact U(1) -> rational charges; anomalies + Majorana nu_R -> q_p = -q_e, q_n = 0 exactly; Majorana not forced. Partial.
- v277 majorana: M1/M2 degenerate pairs, M3 no fit with 3 extra params; Dirac reading native; v276 route unsupported; neutrality open. DECIDED: Majorana adopted (fork NU1); neutrino structure incomplete (open problem NU1).
- v278 reflect: M_R = M P_j (triangle reflection) -> m_nu = H^2 P / M, masses lambda^2 to 2e-14; Q 2/3; M 6.1e14 GeV (y=1); m_bb 1.7-3.9 meV; PMNS still unexplained.
- v279 lepto: P-preserving splittings CP-free (<1e-15); CP ~0.5 x breaking; eta_B needs breaking >= 0.56%; max eta 7.6e-5. Partial.
- v280 radbreak: breaking 0.025-1.7% (y 0.1-1) but CP ~1e-28; H* = P H P exact (generalized CP); eta < 1e-30. FAIL; outside CP input needed.
- v281 gcpmix: J = 0 (1e-15) for the P-preserving rotation family; best fit s12^2 1e-4 (-47 sigma), s23^2 0.023 (-26 sigma). Partial.
- v282 joint: R between Dirac circulant and reflection M_R, 4 params / 5 observables: chi2 2010. FAIL; mixing and CP are inputs.
- v283 qcdde2: refined QCD-DE rho = 3 Hbar H beta(z)/8piG: delta chi2 -7.89 (CPL -6.64); z_q 0.78, dz_q 0.73, Hbar 57.6; switched-constant control -3.05; cbar_H 0.44 (100 MeV). PASS, borrowed; fork DE3 open.
- DE3 DECIDED (user, 10 Dec 19:47): QCD dark energy adopted. v284 qcdfade: rho_DE ratio 0.43 (z 2.5, band 0.36-0.59), 0.28 (z 3); crossing z 0.59-0.67; Lya DH/rd +1.12% vs LCDM (F3 expectation <1% missed, favourable); kill lines K1-K3. Prediction 7.
- v285 qcdswitch: S1 beta=1/(1+eps H/Hbar): dchi2 -2.55, no fading, forward growth 10^(2.4e8); S2 beta=max(0,1-2eps/3): dchi2 +0.56, on at z 4.1, rho(3)/rho0 0.06. Hbar free in both (not fixed by flatness; pre-reg deviation recorded). FAIL; z_q, dz_q inputs. DE3 variants 2/3.
- DECIDED (user, 10 Dec 2026 20:06, option 1): z_q, dz_q accepted as inputs; last DE3 variant NOT spent. DE3 thread CLOSED. Dark energy = QCD-DE with inputs Hbar, z_q, dz_q; prediction 7 live.
- v286 b2slip (paper): S0 slip sense = only native CPT-odd source; S1 EW axiogenesis k_req 5.3e5 FAIL; S2 one slip at nu_R washout freeze-out: T_f 4.6e9, M1 2-5e10 GeV PASS-conditional; S3 helicity route slip 1e-7/T FAIL. Partial; accommodated.
- v287 b2sign: solver T1 72/79 and 28/79 exact; route B sigma = +1 in 4 regimes; c_eff 0.014-0.046 (M1 5e10-3e11); with P-light (c_W/c_Y = tan^2 theta_W) + same-sense: matter iff beta > 0, CONSISTENT. P-light pending user.
- DECIDED (user, 10 Dec 2026 20:32, option 1): principle P-light ADOPTED (the twist couples to light only - no Z-photon coupling, c_W/c_Y = tan^2 theta_W) and a second, EARLY slip (T ~ 1e10 GeV, before recombination) accepted in the snowglobe picture. Route B is Gyre's matter-excess mechanism. B2 CLOSED.
- v288 knotprobe: f_pi 92.1, e 4.26 (Delta-N): r_p 0.688 (-18%), r_n^2 -0.238, M_N 1.70 GeV, crease tube sigma 0.075 GeV^2 (0.39x). FAIL; T0 massless validation 0.5-1.1% (tail-sensitive).
- v289 glueknot: E2/E1 1.634 vs 0++*/0++ 1.720 (G1 weak pass); ordered match +14/+48/+66% (G2 FAIL); 2 vs 7 states below 2 gap (G3 FAIL).
- v290 confine: alpha_c(compact U1) 0.079 between alpha_em and alpha_s but no N-ality; Z3 grain vortices 2.6e38x; twist strings 5.5e21x; Unruh T 176 vs 156.5 MeV (consistent, borrowed). FAIL.
- v291 colourledger: N = 2/c (sigma cancels); c unfixed; T borrowed; cap 2.20 vs 0.99/2.38 nats (not counted). REJECTED.
- v292 emergsu3: 1.58 vs 10.1 bits/link; Z3 N-ality + Y PASS, scale FAIL (first order); qutrit not a 3-parton singlet (C(D+2,3) != 3); chirality bill. NOT VIABLE.
- v293 honeycell: N = (4pi lam/3)(HF/HI)^2 sqrt(Ok); conservative 0.0018 < 4.0 (not excluded); HF/HI max 9.7-65; literal tiling = percolation. PARTIAL.
- v294 sixring: central observer six discs if delta < 0.134; P(>=3|>=1) 0.113/0.037/0.013 (R 1/2/3); octopole 0, quadrupole axial; l=6 m=+-6 82%. PARTIAL.
- v295 inflsector: dN 3.16 (Ok 0.0018); H_I min 3.5e3 GeV (r_min 2e-22) vs max 4.7e13; f > H_I/2pi binding (7.5e12 at r ceiling). CONSISTENT, no failable prediction.
- v296 parentspin: N 53-65; (sigma/H)_0 1e-95..1e-115 vs 4.7e-11; not excluded, undetectable; J alone no pseudoscalar, J.v random sign. PARTIAL.
- v297 resolution: |n| < 1.5e-3 (BBN/LLR via G ~ l^2), |n-m| < 7.4e-8 (clocks/ESPRESSO via alpha ~ (l/l_k)^12); frozen since BBN. CONSISTENT.
- v298 onefield: screening 0.71 fm (m_eff 279 MeV, 2.8e26 x limit); chiral-limit field falloff r^-5.88; no superposition. FAIL.
- v299 swerves: point-particle swerves excluded (1e59-1e118); smoothed fields k ~ l^-4.76, l_min 5.1e-23 m (1.3e-23 at N^-0.5). PASS; window ~5e-23..1e-19 m.
- v300 onerule: BD zero at s .5/1/1.5, P* at 2/2.5/3; cubic residual 0.37; degree-6 Q: G x 0.05, L x -10 (sign flip). FAIL as graded.
- v301 qweight: S0_Q/S0_P* -9.999989; S2_Q +147.8/decade (log only, massless); noise x26 -> l_min 1.2e-22 m. Viable, not adopted. (80-digit run ~25 min, background.)
- v302 qcurv: BD lambda 1.633 reproduced; Q cond_i < 1e-37, lambda 32.66 > 0, a -6.53 -> GCD member -> Box - R/2. PASS; one weight for light + gravity viable.
- v303 tiedq: one kappa -> l_k = l_P sqrt(eps/(alpha lam C_L)) <= 1.9e-34 m vs window 1.2e-22 m: FAIL by 11.8 orders (T1 sign PASS).
- v304 twoscale: E PASS (l_g >= 1e-18 m); D2 (l = 2.096 l_P) l_g 2.4e-10 m - 52 um, l_L <= 5.6e-20 m. Partial: nothing predicted.
- v305 ledgerz: honeycomb R_sheet = sqrt3 R_link; 1/alpha = 2n/sqrt3 = 1.15-3.46 for n = 1-3: FAIL (needs n ~ 92-119).
- Thread closed (11 Dec): one-weight rule shape-only; alpha, G inputs; smoothing window 1.2e-22 - 1e-19 m (CORE_MODEL Inputs).
- KN1, CF1 closed (user, 11 Dec 00:45): borrowed Skyrme knot / QCD; see problems/knot_scale.md, CF1_confinement.md.
- v306 hbleak: honeycomb sphere Kirchhoff rebuild; A ~ (ka)^1.99, c2 <= 2.3e-3, E_A 1.2e20 GeV: PASS (HB1 kill test 1).
- v307 hbtrit: stochastic trits, sigma 0.219 (ka)^1.03; strict E_N 2.5e19 < 3.4e19 GeV (T1 FAIL), path-averaged PASS: PARTIAL.
- v308 hbdither: sigma-delta trits, sigma 0.060 (ka)^1.97, 38x better; D1 FAIL as worded (quadratic vs linear bar), D2 PASS.
- v309 makede: rho_DE ~ cumulative SFH: delta chi2 +54.0 (killed); floor+growth best f0 = 1, growing share <= ~25% (2 sigma).
- v310 ratede: R1 best tau 20 Gyr +0.80; R2 floor 0.52 + rate, tau 12 Gyr: -7.61 (Q2 PASS); share-max field buggy, corrected in json.
- v311 bunchsign: PS f(t), lag 0.1-20 Gyr: f_lag'' < 0 today always -> p > 0 for medium dragged in: FAIL (reversed sign: w0 -0.92, rho<0 by z~1).
- v312 pushout: pure pushed-out best +618 (killed); floor + 7.6% ripple -7.31 (B2 FAIL as worded, share < 0.1).
- v313 everyw: R-B Li HDE at fixed c = 0.6746 (trit equipartition): +47.3 killed; R-A local -> w = -1 exactly (analytic).
- v314 staticcmb: log-normal smear of Planck spectrum; FIRAS s <= 0.0029 -> l_k >= 1.18e-21 m; PIXIE band 1.2e-21 - 5.0e-21 m.
- v315 mirrordm: T_rh <= 6e15 GeV; mirror at 1e18 GeV Omega h^2 <~ 1e-135 (generous): FAIL; DM stays input.
- v316 hblight: Franz rebuild, signs (-1,-1); err 1.4e-4, longitudinal 1.1e-4; trits 0.155 (ka)^1.92: PASS (HB1 3a).
- v317 hbfermion: Weyl kernel c = -i, err 2e-4, RH 9.7e-5; S-readout RH 1e-14 (F2 FAIL as worded); trits 0.181 (ka)^2.08.
- v318 staticpol: mu = 2 s^2; bound 0.024 -> l >= 2.6e-22 m (looser than 1.18e-21); no narrowing.
- v319 hbhiggs: N^-p, 316 tries, nearest 2/15 at 2.0x; BBN drift >= 300x for all p: FAIL. Higgs value an input.
- v320 hbfermi: FK phase e^{-2pi i/3} (Z3); BKSF exact (qubits); qutrit full-space error 2, frozen-state exact: PASS (possible, not native).
- v321 parafermion: ln3/S ~ 1e-79 (10 Msun), e^-S suppression, S=10 at 2e-8 kg: UNOBSERVABLE (third label says 1e15 kg, computed 1e12).
- v322 ladder26: J 0.277+-0.057: rung1 1.2 sigma, sign 4.9 sigma: PASS; Planck block prefers rung 2; alpha/6 LR 2.0.
- v323 epknot: one causal order -> one light cone for all fields: EP structural (PASS); eps < 1.6e-12 if violated.
- v324 everpresent: Model 2 GP (alpha .8824, mu .9804), 500 draws: median +4.4e5, 0 within +9, best refit +274: EXCLUDED.
- v325 h2h: AIC QCD -3.89, rate -3.61, dec4 c -2.92 (refit, DM -10.5%), IV drain -0.52 (xi -0.0066): H2 FAIL. Run takes ~5 min.
- v326 frozen: Scherrer-Sen thawing, w0 -0.945, dchi2 -2.09, dAIC -0.09: R1 FAIL (DE 1.08x at z 3).
- v327 gravthresh: smooth step in rho_m, z_th 2.44, n 2.3, dchi2 -3.30, dAIC +0.70: T1 FAIL.
- v328 overshoot: spring T 10.5 Gyr, zeta 0.60, z_th at edge 6; dchi2 -8.16, dAIC -2.16 (narrow PASS, caveat). ~9 min run.
- v329 voidthresh: local S(rho), dH/H today 5-6e-5 (vs gravity 0.08-0.13): UNOBSERVABLE.
- v330 growthtb: own linear growth, A from Planck LCDM s8 0.811; growth dchi2 QCD +11.6, rate +9.1, dec4 -4.1, over +13.7: DECISIVE (dec4).
- v331 indepgrowth: KiDS-Legacy 0.815, ACT DR6 S8CMBL 0.818; dec4 +2.60, QCD +1.48, rate +0.86, over +2.15: INCONCLUSIVE.
- v332 euclidtable: S8 gaps 0.024 / 0.021, need sigma(S8) <= 0.007 (Euclid 0.002-0.004): E1 PASS; DE-only trio inseparable (E2 FAIL); D_H(2.33) 0.7-1.5% off LCDM (E3 FAIL). DECISIVE for classes.
- v333 fingerprint: w0 QCD -0.938, rate -0.893, overshoot -0.988 (sigma 0.02: rate|over 4.8, QCD pairs 2.3-2.5); H(3-5) <= 0.35 sigma, drift <= 0.3 cm/s, ISW <= 2%: PARTIAL.
- v334 shed (code/knot): E1 1.197, E2 1.958, E3 <= 2.766, p 0.76: concave (T1 PASS); excited-knot generations capped at 3x (T3 FAIL). PARTIAL.
- v335 tension: rho_L 1.1e-123 rho_P; route 2 needs n 223-227, candidates 57-132 (Hubble cells 256, drifts); route 3 frozen R miss 1e9-1e95, Hubble today 4x (drifts), needs R 2.0 c/H0: PARTIAL.
- v336 bits: B1 Page tent rss 0.17 vs flat 3.28 (FAIL, black hole); B2 Poisson aniso 1.12 vs lattice 1.43 (PASS); B3 p 1.79 (FAIL as worded, area-like). PARTIAL.
- v337 sponge: SS_2 FLAT (beta 0.92, S/N vs f(1-f) ratio 1.00-1.11), SS_2.5 FLAT (borderline), SS_3/3.5 SADDLE, FP/CP SHELL, BH control BLACK HOLE: PASS.
- v338 twocap: I/N(0.4) 0.310 vs flat 0.292 (M2 PASS); k 1.156/1.067/1.024; beta 0.95 (L1 PASS); I/N(0.15) 0.0096/0.0081/0.0106 not falling (M1 FAIL): FAIL.
- v339 shortcut: I/N(0.15) 0.0106 -> cut 0.0034 (D1 FAIL); I/N(0.4) 0.310 -> cut 0.090; X overcounts 3-5x (D2 FAIL). Long links carry the tube.
- v340 sharpen: I/q(0.15) m1 0.0108, m2 0.0092, m3 0.0086 (S1 FAIL); I/q(0.4) m3 0.329 vs flat 0.306 (S2 PASS): FAIL. Residual intrinsic.
- v341 routed: I/S_half f<=0.25 = 0 (W1 PASS), first > 0.05 at f 0.30 (W3 PASS), f 0.40 0.444/0.657/0.745 vs flat 1.142 (W2 FAIL): FAIL.
- v342 routed2: R 16 0.791, R 20 0.834 vs flat 1.142 (W2 FAIL); W1, W3 PASS; a+b/R -> 1.113 (97.5% of flat). FAIL.
- v343 curvsel: INVALID (kappa=0 two-cap f 0.45 off 4.9% > 2%; optimiser unstable). Raw best kappa 0.30 not a result.
- v344 curvsel2: exact solver (1e-9); best kappa 0.15 [0.10, 0.15], chi2 2.0 vs flat 12.2: CURVED (closed). N trend 0.20/0.15/0.15.
- v345 z3dips: bubble collapses, junction pair annihilates (D1 FAIL); 2 species (D2 FAIL); Y at 117.5-123.1 deg (D3 PASS, generic). PARTIAL.
- v346 dipgrav: eta Ti/Pt: energy 0, knots 9.0e-4, constituents 4.2e-2, entropy 1.0 (bound 1.5e-15): FAIL - ledger must count energy.
- v347 dmmass: scales miss W [2e-21,1e-19] eV by 12-47 orders; nearest pair sqrt(mH mL) 1.8e-18 (-1.25): FAIL.
- v348 unify: 1/alpha at 5.8e18 GeV = 33.5/48.8/52.1 (spread 55%); crossings 1.1e13/1.7e14/2.9e16; delta b1 -2.74; tau_p 7e46 yr: FAIL.
- v349 unifyfix: ledger universal (L1 FAIL); best spreads 7.3% (1 TeV), 3.8% (1e10), 11.4% (1e15) vs 3% (L2 FAIL). UF1 closed.
