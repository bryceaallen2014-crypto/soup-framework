# v197: light-rotation angle from one full twist of the medium (pre-registered, code/biref_predeclared.md): PASS (connection, not discovery)
Prediction: beta = n alpha / 2 = n x 0.2091 deg (theta-term with standard normalisation, c_gamma = 1, theta winding 2 pi n).
- n = 1: 0.209 deg vs joint ACT+Planck 0.277 +- 0.057 (1.2 sigma); vs ACT DR6 0.215 +- 0.074 (0.1 sigma). PASS.
- n = 0 excluded at 4.9 sigma (joint); n = 2 (0.418 deg) excluded at 2.5 sigma. Only n = 1 survives. PASS.
- Frequency independent: consistent with Planck (Eskilt 2022, n = -0.35 +0.48 -0.47).
What is gyre and what is borrowed:
- Borrowed: the topological theta-term and its normalisation; the same 0.21 c_gamma deg number is published for string-axion domain
  walls (Lee, Murai, Takahashi, Yin 2025) and quantized rotation from axion strings (Agrawal, Hook, Huang 2020).
- Gyre's contribution: c_gamma = 1 is not a choice, because light is built from the medium itself (C12), so the medium's twist angle
  IS the theta angle; and the twisted shell supplies the one winding.
- Weak point: why exactly ONE winding between last scattering and today (not before, not more)? Not derived. Needs a timing argument
  (e.g. the twist relaxes once as the bubble's horizon passes some scale).
Sharp, failable predictions now on record:
1. Future measurements converge to 0.209 deg (to the precision of Simons Observatory / LiteBIRD, ~0.01-0.05 deg), not 0.28.
2. No frequency dependence. 3. No large direction dependence. 4. Lensed quasar images show the same rotation (no wall between).

## v198 (pre-registered, code/onewinding_predeclared.md): why one twist - PARTIAL
- W1 rolling exactly one period: FAIL. A field rolling down a tilted periodic potential has no reason to stop after exactly 2 pi;
  generic outcomes are a fraction of a period or many periods.
- W2 closed wall: PASS on (a)-(c), with a new ingredient flagged.
  (a) Any closed 2 pi wall that contains us and lies inside the last-scattering sphere gives exactly one crossing on every line of sight,
      wherever we sit inside it: isotropy and quantization without fine-tuning our position.
  (b) New ingredient: the medium's twist angle must have a tiny mass, 1e-33 eV < m < 3e-29 eV, so walls form after recombination.
      This is the published string-axion domain-wall picture (Lee, Murai, Takahashi, Yin 2025) in gyre language.
  (c) Failable predictions (moratorium satisfied):
      1. The rotation of CMB light from reionization (z ~ 8, large angular scales) is quantized too: either 0 deg (the wall lies between
         z ~ 8 and z ~ 1100) or 0.209 deg (the wall is closer than z ~ 8). Nothing in between.
         LiteBIRD can measure this separately.
      2. No extra direction dependence from the wall's position (every line crosses once).
      3. Polarised sources beyond the wall (radio galaxies, quasars) show 0.209 deg; nearer ones show 0. Too small for current radio data (~1-2 deg).
- Open: why the gyre's medium would form one closed wall around us (not none, not several). Probability, not derivation.

## v203 (pre-registered, code/wall_predeclared.md): when the twist wall forms, and whether it is too heavy - FAIL (T2), prediction sharpened
- T1 window: walls form after the oldest light if 1.4e-33 eV < m < 3e-29 eV.
- T2 FAIL: if theta is the medium's own twist with grain-scale stiffness (f ~ 1e27-1e28 eV), the wall is 6.5e4 to 3.5e10 times too heavy
  for the Zel'dovich-Kobzarev-Okun limit (~(1 MeV)^3). Allowed: f below ~1e16 GeV (m ~ H_0) down to ~6e13 GeV (m ~ H at recombination).
  So the twist angle that rotates light is NOT the grain-scale medium; it lives at a GUT-like scale or below. The c_gamma = 1 argument
  (light built from the medium) survives only if this lower-scale twist is itself a mode of the medium's twist field.
- T3: in the usual scaling regime (~1 wall per Hubble volume) a line of sight to the oldest light crosses ~3 walls, each adding +-0.209 deg
  with random sign: patches ~18 deg across (multipoles L ~ 10), little net isotropic rotation. That contradicts a clean isotropic 0.209.
  The single-wall picture needs a NON-scaling, late wall: m near H_0, formed at z of order 1, enclosing us.
- Sharpened prediction (replaces v198's "0 or 0.209"): a late wall lies closer than the reionization era, so the reionization-era
  rotation must EQUAL the recombination one, 0.209 deg. Also: little large-scale anisotropy; polarised radio sources beyond the wall
  (z above ~1) rotated by 0.209 deg, nearer ones not.
- Status of the light-rotation thread: the number (alpha/2) stands; the gyre's claim that the medium itself does it is weakened (needs a
  lower-scale twist mode, f < ~1e16 GeV, m ~ 1e-33 eV).

## v204 (pre-registered, code/twistmode_predeclared.md): a low-energy twist mode - PARTIAL, one viable mechanism
- M1 eta'-like overall phase of a U(2) medium field: gets its mass from strong-force instantons (~GeV), far too heavy. FAIL.
- M2 hidden potential at the dark-energy scale (~2 meV) plus walls: f < 1e16 GeV forces m ~ 5e-31 eV, so walls form at z ~ 70, between
  recombination and reionization, in a scaling network (patchy, reionization rotation 0). Clashes with the single late wall. FAIL.
- M3 "quintessence twist" (VIABLE): the twist angle's potential is the dark energy itself; it rolls slowly and forms no walls (so the
  wall-weight limit does not apply). Light rotation = (alpha/4 pi) x (field roll)/f. With DESI-like dark energy the roll since the
  oldest light is 0.15 (CPL, w > -1 part only) to 0.92 (constant w = -0.75) reduced Planck masses, so beta ~ 0.28 deg needs
  f ~ 4e16 to 3e17 GeV: sub-Planckian, GUT-like. Prior art: quintessence-axion birefringence (Carroll 1998; Fujita, Murai, Nakatsuka,
  Tsujikawa 2021; Lin & Yanagida).
- Cost: beta is no longer quantized at alpha/2; f is fitted. Gain: ONE field gives dark energy, its evolution, and the light rotation,
  which ties together three gyre threads (the gyre's own evolving-dark-energy preference, v195's tension, and v197).
- Failable consistency relation: beta and the dark energy's w(z) must give the same f. If dark energy turns out to be exactly a
  cosmological constant (no roll), M3 predicts no rotation, so a confirmed beta ~ 0.2-0.3 deg would kill it. Reionization-era rotation
  ~ equal to the recombination one (the field rolls late). No large anisotropy.
Two rival gyre readings are now on record: (A) one late wall, beta = 0.209 deg exactly; (B) quintessence twist, beta tied to w(z).
Future data separate them: a beta pinned at 0.209 favours A; a beta that tracks the dark-energy fit favours B.

## v205 (pre-registered, code/readingB_predeclared.md; code/readingB.py): reading B vs data - FAIL
- Periodic twist potential V = Lambda^4 (1 + cos theta), thawing since recombination, c_gamma = 1. Grid f = 1e16-2.4e18 GeV,
  starting angle 0.05-3.0. Below f ~ 1e18 GeV the field oscillates instead of acting as dark energy (no solution with Omega_DE = 0.69).
- Models with DESI-like w0 (-0.85 to -0.65): roll at most 0.66 rad, so beta at most 0.022 deg vs the needed > 0.163 deg. FAIL by ~8x.
- v204's estimate treated the roll as unbounded; a compact angle with a periodic potential cannot roll far enough.
- Reading B survives only with c_gamma ~ 10-13, which drops the gyre's "light built from the medium" (c_gamma = 1) argument.
- Consequence: the gyre's reading of the light rotation is A: one late twist wall, beta = alpha/2 = 0.209 deg, with the v203 caveat
  that the wall's field must be stiff only below ~1e16 GeV (not the grain scale).

## v206 (pre-registered, code/lowtwist_predeclared.md): why a low-energy twist mode? - FAIL
- L1 Skyrme-field phase: stiffness f_pi passes the weight limit, but any such phase gets its mass from the strong force (~100 MeV
  to GeV), 40 orders above 1e-33 eV. FAIL.
- L2 neutrino-mass schizon (m ~ m_nu^2/f): m ~ H_0 needs f ~ 1.8e21 GeV, far above the 9e15 GeV limit. FAIL.
- L3 stiffness at the forces' near-meeting scale: alpha1-alpha2 (~1e13 GeV) passes, alpha2-alpha3 (~1e17) fails; either way the mass
  still needs a separate energy scale Lambda ~ 4e-6 to 1e-4 eV that nothing in the gyre supplies. FAIL (f possible, m not).
Conclusion: no gyre mechanism fixes both numbers. Reading A's light-rotation angle (alpha/2) does not depend on f or m, so the
   prediction stands, but its carrier field (stiff below ~1e16 GeV, mass ~1e-33 eV) is an input, as in the string-axiverse literature.

## v210 (pre-registered, code/logdrift_predeclared.md; code/logdrift.py): matter-sourced twist drift - PASS as a viable idea (reading C)
- Gyre reading: knots are twisted medium, so matter sources the twist angle (coupling beta). In the matter era the field drifts at a
  steady 2 beta per e-fold (known attractor; computed slope 1.99 at z = 10). No walls, so no wall-weight limit.
- Shape prediction (independent of beta and f): rotation grows roughly with ln(1+z). Reionization-era light (z ~ 8) is rotated by
  R = 0.30 of the oldest light's rotation: ~0.084 deg if the CMB value is 0.277 deg. Reading A predicts R = 1. LiteBIRD can separate them.
  Other sources: z = 1: 0.020 deg, z = 2: 0.036, z = 20: 0.12, z = 100: 0.19 (scaled to 0.277 at z = 1100).
- Parameters: matching 0.277 deg needs f = 1.5 beta M_P; the Cassini cap beta < 3.4e-3 gives f < 1.25e16 GeV (GUT-like scale).
  The coupling is fitted (one number), the shape is not.
- Owed checks: (1) equivalence principle - the coupling must be universal to mass-energy; if it couples to baryon number, MICROSCOPE-type
  limits are far tighter; (2) a field that couples to matter as a scalar AND to light's helicity as a pseudoscalar violates CP:
  check monopole-dipole force and electric-dipole-moment limits; (3) future: BepiColombo-level gamma tests reach beta ~ 1e-3.
Readings now on record: A (late wall, R = 1, beta = alpha/2 exactly), C (matter-sourced drift, R ~ 0.30, beta fitted). B failed (v205).

## v211 (pre-registered, code/readingC_checks_predeclared.md): reading C's equivalence-principle and CP checks - PASS (with a tighter coupling)
- EP: materials differ by ~1e-3 in electromagnetic binding (or baryon number per mass), so eta ~ 2 beta^2 x 1e-3 < 1e-15 needs
  beta < 7e-7 (much tighter than Cassini's 3.4e-3). Then f = 1.5 beta M_P < 2.6e12 GeV. Sub-Planckian; no walls, so no wall limit. PASS.
  Consequence: the fifth force is far too weak for BepiColombo; reading C's only near-term test is the rotation ratio R = 0.30.
- CP: induced EDMs ~ 1e-56 e cm, about 30 orders below limits. PASS.
- Order-of-magnitude estimates; a composition-specific calculation would sharpen the beta limit, not change the conclusion.

## v212 (pre-registered, code/handedness_predeclared.md): the handedness puzzle - PASS (the puzzle was my error), plus a second route
- H1 PASS: the 1e-9 matter excess is measured relative to PHOTONS. After matter and antimatter annihilated (~1 second after the start),
  essentially no antimatter is left, so since recombination the net knot handedness IS the baryon density. A source proportional to
  baryon number behaves like matter (Omega_b tracks Omega_m), so the drift and the ratio R = 0.30 are unchanged; the coupling per unit
  matter just carries a factor Omega_b / Omega_m = 0.16 (or 1 if dark matter is also made of same-handed knots). The v211 limit applies
  to baryon-number coupling at the same order (baryon number per mass differs by ~1e-3 between materials).
  Correction: my last update said this source would be suppressed by 1e-9. That was wrong.
- H2 PASS (alternative): in a medium with a built-in handedness, compression couples to twist (chiral mechanical metamaterials do this:
  Frenzel, Kadic, Wegener, Science 358, 1072 (2017)). The user's 9 Dec choice "the bits are twisted one way" supplies that handedness,
  so mass itself would push the twist, matter and antimatter alike. The medium's chirality must then be tiny (< ~1e-6, from v211).
  Side prediction (very small): gravity would carry a trace of handedness (left/right gravitational waves slightly unequal).
- Both routes keep reading C. H1 needs no new ingredient; H2 reuses the user's twisted-bits choice.

## v214 (pre-registered, code/RvsLambda_predeclared.md; code/RvsLambda.py): reading C vs the gyre's fluctuating dark energy - PASS
- R (reionization / oldest-light rotation) with dark-energy noise of relative size eps (300 histories each; Euler step check: eps = 0 gives 0.302,
  matching v210):
  eps 0.01: 0.299-0.306; eps 0.03: 0.291-0.315 (PASS); eps 0.1: 0.27-0.35; eps 0.3: 0.19-0.46 (middle 95%).
- Reading C's prediction is robust at the noise levels data allow; even large noise never brings R near reading A's value of 1.
- So the gyre's two information-thread results (bit-count dark energy, v213; matter-pushed twist, v210) fit together.

## v219 (pre-registered, code/readAC_predeclared.md, SHA fbd74041...): A vs C is decidable by LiteBIRD - PASS (forecast)
- Reading A: beta_reion - beta_rec = 0. Reading C (R = 0.30): -0.70 beta_rec = -0.143 / -0.146 / -0.194 deg for beta_rec = 0.204 / 0.209 / 0.277.
- LiteBIRD sigma(delta_beta) ~ 0.05 deg (Sherwin & Namikawa 2021): separation 2.9 / 2.9 / 3.9 sigma. D1 PASS (>= 3 at 0.277).
- D2: newest ACT DR6 constant-angle fit (axion-mass analysis, 2026) beta = 0.204 +- 0.058 deg; reading A's 0.209 is 0.09 sigma off.
  Same ACT data as 0.215 +- 0.074 - not independent support.
- D3: that analysis excludes several windows in log10(m/eV) = -28 to -26.5 and finds m <~ 3e-29 eV (frozen through recombination) fits
  as well as a constant angle (~84% of posterior). Reading A's m ~ 1e-33 eV is inside; reading C unaffected at ell > 600.
- Ground-based ACT/SPT/SO cannot test A vs C: reionization only affects ell <~ 20-30. LiteBIRD (or pSZ tomography) is the decider.

## v221 (pre-registered, code/anisoC_predeclared.md, SHA 1e67f8ee...): does reading C's rotation track matter across the sky? - FAIL (on paper)
User-chosen lead 2 (after the v220 review). Idea: if matter pushes the twist, lines of sight with more matter rotate more, so a map of
CMB rotation would correlate with lensing/galaxy maps; reading A (one wall) predicts a uniform rotation.
- The twist's local response to matter is potential-like: dphi = 2 beta M_P Phi (same Poisson structure as a fifth-force scalar), while
  the background drift since recombination is 12.6 beta M_P. Rotation depends only on the endpoints (Chern-Simons), so the sky-varying
  part is beta_bar x 2 Phi / 12.6 ~ beta_bar x Phi / 6.3, with Phi ~ 3e-5.
- Predicted: rms ~1e-6 deg; scale-invariant amplitude A_CB = 2.5e-12 (beta 0.209) to 4.5e-12 (0.277); even x9 for super-horizon factors,
  4e-11. Pass line 1e-3; SPT-3G limit 0.027 (95%) is 6e9-1e10 times higher. N1 FAIL. Reading A: none (N3).
Pause and analyse: the lead assumed rotation tracks density contrast (order 1 on small scales). It tracks the potential (1e-5), because
the twist field is light and long-range, like gravity. A short-range (massive) twist would track density, but then it would not drift
cosmologically, which reading C needs. So the lead fails for a structural reason, not a parameter choice.
Consequence: anisotropic rotation cannot separate A from C. Both predict "no anisotropy at any planned sensitivity": a detected
anisotropic rotation (A_CB well above 1e-10) would therefore count against BOTH readings - a new shared kill condition for O1.

## v222 (pre-registered, code/radioA_predeclared.md, SHA 00496da5...): reading A's late wall vs radio-source polarization - PASS (consistency) + forecast
User-chosen lead 1. Reading A: one wall at z of order 1; sources beyond it rotated 0.209 deg, nearer ones not. Reading C: 0.027 deg at z = 2.
- R1 PASS: radio-jet polarization (Battye, Jackson & Browne, PRL 2026, arXiv:2607.02664): 0.2 +- 1.0 deg (X band, 2111 sources),
  0.6 +- 0.6 (all bands); redshift-binned reanalysis (arXiv:2610.39449): 0.4 +- 0.9 deg, a constant angle fits, no step resolved
  (dz = 0.5 bins, errors ~1 deg). 0.209 deg sits 0.0-0.2 sigma away. Old UV radio-galaxy limits (~1-2 deg) also pass.
- R2 forecast (sigma ~ 1/sqrt N from 1.0 deg at N = 2111): sigma = 0.15 deg at 1e5 sources, 0.046 deg at 1e6. Seeing A's 0.209 deg at
  3 sigma needs ~4.3e5 X-band-quality sources beyond the wall; separating A from C at z ~ 2 needs ~5.7e5. The authors' own estimate
  (0.1 deg with ~1e5 sources) is a little more optimistic. Radio surveys can test the wall's STEP in redshift, which LiteBIRD cannot:
  the two are complementary (LiteBIRD: reionization vs recombination; radio: z < 3 vs CMB).
- R3: any detected late rotation of O(1 deg) at z < 3 kills A (its total is fixed at 0.209 deg); C allows at most ~0.03 deg there.
Combined decision table for O1 (light rotation): A = 0 below the wall, 0.209 above, same at reionization and CMB, no anisotropy.
C = smooth ln(1+z) growth (0.02 deg at z = 1), 0.30 ratio at reionization, no anisotropy. Plain LambdaCDM = 0 everywhere.

## v230 (pre-registered, code/winding_predeclared.md, SHA 54fd06c6...): why exactly one winding? - PARTIAL (weak point not solved)
The flagship needs a net 2 pi change of the twist angle along every line of sight to the CMB; data force n = 1 (n = 0 out at 4.9 sigma,
n = 2 at 2.5 sigma) and show no anisotropy. Three candidates, judged on isotropy, a reason for "one", and energy:
- W1 FAIL - spatial wall network (reading A as written, v203): walls forming at z_f ~ 1 sit ~one comoving Hubble radius apart (5.0 Gpc);
  CMB photons can only meet walls that exist after z_f, i.e. within 3.4 Gpc of us, so ~0.7 crossings per line of sight with random signs.
  Generic sky: patches of n = 0 and n = +-1 at least ~20 deg across - strong large-angle anisotropy. Isotropic n = 1 needs us inside a
  closed wall (a special, Copernicus-violating position). No reason for one.
- W3 FAIL - winding fixed by the bubble's boundary: between two interior points (CMB emission, us) the net winding is zero unless the
  wall is a surface centred on us.
- W2 PARTIAL - temporal phase slip: the twist angle steps by 2 pi everywhere at once at some z_step (e.g. one step down a tilted periodic
  "staircase" potential, or a global roll by one period). Isotropic by construction, no walls, no anisotropy; kinetic cost of one turn
  per Hubble time = (2 pi)^2 f^2 / (6 M_P^2) = 1.1e-4 of critical for f = 1e16 GeV. But "exactly one step" is set by free parameters
  (tilt and barrier height), not derived.
Pause and analyse: the flagship's 0.209 deg rests on n = 1, which is fitted by observation, not derived. W2 (call it reading A') is the
cleanest form: it removes A's centring problem and makes the same observable predictions - rotation 0.209 deg for sources beyond z_step,
0 nearer, identical in every direction, reionization = recombination. z_step is one new free number; radio jets (v222) and LiteBIRD (v219)
test it exactly as they test A. Still owed: a gyre reason why the staircase took ONE step since recombination (e.g. the step triggered by
a cosmic event at a definite epoch - matter-Lambda equality at z ~ 0.3 is a natural candidate, untested).

## v232 (pre-registered, code/sign2_predeclared.md, SHA 1476b7e0...; code/sign2.py): the sign, re-derived without conventions - PASS (consistency)
The 6 Dec sign chain used four coupling conventions (~80% confidence). This version uses only physical statements:
- L1 PASS (algebra): with omega_pm = k -/+ (g/2) theta_dot, for either sign of g theta_dot the helicity made tachyonic (amplified) while the
  twist winds is the same helicity slowed while the twist keeps winding in the same sense.
- L2 PASS (numerics): positive-helicity light (E turning counterclockwise for an observer facing the source) lagging by 0.2 rad turns the
  linear polarisation by -5.73 deg = clockwise for that observer, i.e. beta > 0 in the CMB convention (Komatsu 2022; Cosmoglobe).
- L3 sourced: the matter (not antimatter) excess needs POSITIVE hypermagnetic helicity (Kamada & Long 2016); the photon inherits the
  hypercharge twist with a positive factor (cos^2 theta_W).
- L4 gyre assumption: the late twist keeps turning in the sense that made matter.
Result: beta > 0, as measured. The convention bookkeeping is gone; the sign rests on L4 alone. Honest grade: L4 was adopted after the
first (convention-based) chain gave beta < 0, so the sign is a CONSISTENCY RELATION, not a blind prediction:
  matter (not antimatter) + same-sense release  =>  clockwise rotation.  CP mirror (antimatter universe) => anticlockwise.
Corollary (testable in principle): the chain needs the primordial (hyper)magnetic helicity to be positive; intergalactic magnetic fields
of negative helicity would break it (Kamada-Long also need positive). Literature check of measured intergalactic helicity sign: owed.

### v232 follow-up (literature, 2026-12-09): intergalactic magnetic helicity sign - NO measurement; sign thread closed
- Tashiro, Chen, Ferrer, Vachaspati (MNRAS Lett. 445, L41, 2014) reported a parity-odd signal in Fermi-LAT diffuse gamma rays,
  interpreted as LEFT-handed (negative) helicity, ~1e-14 G on ~10 Mpc scales - opposite to what the v232 chain needs.
- Re-analysis with >11 years of data (Kachelriess & Martinez, Phys. Rev. D 102, 083001, 2020): the 2.5-year hint was a statistical
  fluctuation (look-elsewhere effect neglected). Current status: no detected helicity of either sign.
- The field Kamada-Long need (B0 ~ 1e-17 G, coherence ~1e-3 pc) lies far below the coherence lengths the blazar-halo method probes
  (~10 Mpc - 10 Gpc, Long & Vachaspati 2015). So L3/L4 are not testable this way soon.
Verdict: the v232 chain stands untested and uncontradicted. Sign thread closed: beta > 0 is a consistency relation resting on one
assumption (same-sense release), with no current external check.


## v245 (pre-registered, code/nwind_predeclared.md): n = 1 as the minimal slip - PASS
With the photon field compact and charges whole (v235-v244), the twist angle is periodic. Reece 2023 (arXiv:2309.03939): in the
minimal Standard Model gauge group E + (4/3)N is an integer, so a slip of the photon's own twist (no gluon coupling, N = 0) has integer
E, and a full 2 pi slip rotates light by E alpha/2. Allowed values form a LADDER:
  beta = k x alpha/2 = k x 0.2091 deg (k integer).
n = 1 is the smallest non-zero rung: derived as minimal rather than fitted (supersedes v230's "fitted" on this point; why a slip
happens at all is still assumption A'). ACT DR6 0.204 +- 0.058 deg sits on k = 1 (-0.09 sigma); k = 0 and k = 2 are 3.5-3.7 sigma away.
NEW PREDICTION P-ladder: a precise future measurement must land on a multiple of 0.2091 deg. Landing on a multiple of alpha/6 =
0.0697 deg but not of alpha/2 would mean the slip also moved the gluon angle; landing on neither kills a single full slip.
Caveat: a half slip from a hilltop with E = 2 also gives 0.209 deg.


## v246 (pre-registered, code/bubble_predeclared.md): the slip as ONE vacuum bubble containing us (reading A'') - PASS
Literature first (disclosed): Kaloper's Discretely Evanescent Dark Energy (arXiv:2506.04317) - membranes nucleate, discharge a
4-form flux, step the vacuum energy down, and a wall crossing rotates polarization discretely (arXiv:2605.11065).
Gyre version: one bubble of new vacuum nucleates after recombination; its wall is a 2D layer across which the twist winds once (2 pi).
- B1: in flat LambdaCDM, 400,000/400,000 CMB lines of sight cross the wall exactly once. A light-speed wall can be entered once and
  never left, so every CMB photon gets ONE slip, from every direction, wherever we sit inside. "Why one, and why isotropic" now come
  from geometry instead of a tuned staircase.
- B3 NEW SIGNATURE: the redshift where rotation switches on for radio sources depends on direction (we are generically off-centre):
  median spread (max-min)/mean = 4 across the sky. A global time slip (A') has one onset redshift everywhere. Radio-polarization
  surveys (v222 sample sizes) can tell A'' from A'.
- B4 COST: about one such bubble needs a nucleation rate ~8 H0^4 - the coincidence is moved, not removed (like Lambda ~ H0^2).
  Typical nucleation redshift 1.3 (0.8-2.0), so reionization-era light is rotated too: LiteBIRD ratio 1 (as A'-late).
Possible bonus (not tested): in DEDE the vacuum energy steps down inside the bubble, so distant supernovae beyond the wall would sit
in a different vacuum - an evolving-dark-energy-like signal at z ~ 1. Worth a pre-registered look against DESI.


## v247 (pre-registered, code/destep_predeclared.md): a vacuum step at the bubble wall vs DESI + Planck + Pantheon+ - FAILED
Light-cone step in dark energy at redshift z_w, amplitude D, profiled over z_w = 0.1-3 (code/destep.py, destep.json).
- S1 FAIL: best gain over LambdaCDM is 3.8 in chi2 (needed 6.2; CPL gains 6.6).
- S2 FAIL: the data lean to the opposite sign (D = -0.15 at z_w = 0.8: LOWER vacuum energy beyond the wall), not DEDE's discharge.
- S3: a DEDE-sign step is limited (95%) to D < 0.004, 0.023, 0.035, 0.10, 0.18 for z_w = 0.8, 1.0, 1.3, 1.6, 2.0.
Pause and analyse. Diagnosis: DESI's evolving-dark-energy preference is not a step up into the past; it prefers dark energy that was
lower at z ~ 1 than today (or a bump near z ~ 0.5), the opposite of a discharge seen from inside. Possible fixes: none needed for
0.209 deg - reading A'' requires only the twist slip at the wall, and the vacuum step may be tiny. A direction-dependent supernova test
(the bubble is off-centre) could still look for a small step. Decision: record the bound; keep A'' with "vacuum step <~ few % of Lambda";
drop the hoped-for link to DESI.


## v256 (pre-registered, code/wall_predeclared.md): is the slip wall light enough? - PASS
Updated Zel'dovich-Kobzarev-Okun bound: G sigma L0 <= 5.6e-6 -> wall tension <= (1.06 MeV)^3. For a twist wall (sigma = 8 m f^2) with
m = H at the slip (z ~ 1.3, 3.1e-33 eV), the twist field's scale must be f <= 7.0e15 GeV - natural, just under the GUT scale. Photon
coupling 1.7e-19 /GeV, far below limits. The rotation itself (alpha/2) does not depend on f or m.
New prediction: f < 7e15 GeV. Near that limit the wall's gravity would leave a large-angle CMB imprint of up to ~5e-6 - possibly tied
to the known large-scale CMB anomalies (a test to pre-register).


## v257 (pre-registered, code/radioB_predeclared.md): can radio sources tell one bubble (A'') from a global slip (A')? - not in practice
A global slip with a well-chosen switch-on redshift matches the bubble pattern for all but ~0.7% of sources, so 3 sigma needs ~6e7
sources (IQR 2e7-2e8) - 100-150 times more than detecting the step at all (v222: 4-6e5). Radio surveys can test step vs no step; the
bubble's direction-dependent onset is too weak to see. The wall's large-angle CMB imprint (v256) is the better route to A''.


## v258 (code/wallcmb_predeclared.md; literature read first): the wall's CMB imprint - FAILED (no anomaly explanation, no A''/A' test)
An off-centre spherical wall is axisymmetric about one axis, so its CMB imprint is pure m = 0; the observed quadrupole and octopole are
planar (m = +-l) about their shared axis - the opposite shape. The wall does not explain the alignment anomaly, and its imprint (~f^2)
fades for f below its maximum, so nothing on the CMB separates one bubble from a global slip.
THREAD STATUS (0.209 deg): complete short of new data. Testable: rotation on the 0.2091 deg ladder; LiteBIRD ratio 1; the radio step
(4-6e5 sources); twist scale f < 7e15 GeV. Untestable in practice: bubble vs global slip. Assumed: why a slip (bubble rate ~H0^4).

## v322 (pre-registered, code/ladder26_predeclared.md, SHA on file; code/ladder26.py, ladder26.json): the ladder vs 2025-26 data - PASS
- L1 PASS: joint ACT DR6 x Planck (arXiv 2608.06480) 0.277 +- 0.057 deg is 1.2 sigma from rung 1 (0.2091); rung 0 at 4.9 sigma, rung 2
  at 2.5 sigma. Equal-prior probabilities: n = 1 0.91, n = 2 0.09.
- L2 PASS: positive at 4.9 sigma (the sign predicted by P-light / route B, v287).
- Per data set: ACT DR6 alone 0.215 +- 0.074 (n = 1 0.96); ACT x ACT 0.207 +- 0.073 (0.97); WMAP9 + Planck PR4 0.342 +- 0.093
  (n = 2 0.66); Planck block 0.387 +- 0.094 (n = 2 0.82). The ground-based data sit on rung 1; Planck leans to rung 2.
- L3: the alpha/6 rival ladder's rung 4 (0.279) matches the joint value (likelihood ratio 2.0 - not significant). Telling 0.2091 from
  0.2788 at 3 sigma needs sigma < 0.023 deg (Simons Observatory / LiteBIRD class, calibration-limited).
- L4: sharpened kill lines recorded on the prediction sheet.
