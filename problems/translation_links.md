# v213: rebuilding the 2D -> 3D translation with links (pre-registered, code/translation_predeclared.md): PASS (prior art; reconnection)
T1 (consistency): an accelerating universe's horizon radiates at T = H/2pi. During inflation this horizon emission is the standard
   source of the density seeds: the soup's "2D layer makes 3D structure" has a working, established version - the horizon (the links
   crossing it) feeds fluctuations into the bulk. No new number.
T2 PASS: dark energy as the statistical noise of all grains processed so far. 4-volume of our causal past (LambdaCDM) = 0.125 (c/H0)^3/H0
   = 6.4e242 Planck units, so Lambda ~ V^(-1/2) = 4.0e-122 against the observed 2.9e-122 (Planck units): ratio 1.37.
   This is Sorkin's causal-set estimate (prior art, made before dark energy was discovered), recomputed here.
   For the soup it reconnects the user's "information universe" idea (2026-12-04: expansion as outside information being processed):
   the size of dark energy is the square-root noise of the number of bits (events) the universe has processed.
T3: in this picture Lambda fluctuates in size and sign about once per Hubble time, so dark energy evolves (cf. DESI hints).
   Caution: everpresent-Lambda fits to data are stochastic; only some random histories fit (Zwane, Afshordi, Sorkin 2018).
Reading: the 2D -> 3D translation survives in two established forms - horizon emission seeds structure, and the count of processed
   bits sets dark energy. Neither makes particles directly (D1 still stands), but both are information-to-matter steps.

## v215 (pre-registered, code/budget_predeclared.md): the bubble's bit budget as the reason for our history - FRAMING (no test yet)
- B1 PASS (consistency): the final-horizon entropy for today's Lambda is S_tot = 3.3e122; the square root of the grains processed so far
  is 2.5e121. We have used 1/13 of the budget in these units; the 4-volume must still grow ~170x before it runs out.
- B2: in a near-de Sitter future that takes ~1.7 Hubble times (~24 billion years). A fixed budget turns the random walk into a bridge
  that must land on Lambda_inf: the noise shrinks as the budget runs out, so dark energy settles toward a true constant. (This is the
  "w -> -1" ending that v195 asked for, though the counting rule that needed it was demoted in v196.)
- B3: no number current data can test. Recorded as a framing that answers the user's earlier question (a fixed budget at bubble
  formation), not as a result. A testable version would need the bridge's effect on the PAST noise (smaller early fluctuations than
  free everpresent Lambda), which needs a full stochastic model.

## v216 (pre-registered, code/early_predeclared.md, SHA b8dbd7a7...): early-universe quiet test - FAIL
Gives v213/v215 a failable test. Rule taken literally: every grain adds +-1, Lambda = alpha W(V)/V, alpha = 1 (and 0.72, v213's match).
Engine: code/ever.py history() (Ahmed-Dodelson-Greene-Sorkin recipe). Script code/early.py, results code/early.json.
- E1 FAIL: in the radiation era V grows as t^4 and H^2 as t^-2, so the dark-energy fraction has a constant rms = 2.73 alpha (analytic).
  At alpha = 1 the "dark energy" swings at ~3x the total density; a negative swing collapses the universe. 0 of 2000 histories survive at
  alpha = 1, 0 of 2000 at alpha = 0.72, so none are quiet at z = 1090 and z ~ 1e8 (pre-registered need: 5%, bound |Omega_DE| < 0.06).
- E2 no rescue: the v215 bridge pins the END of the walk; early variance factor 1 - N/N_tot = 1.0. (Answers v215 B3's open hope that
  the bridge would quiet the past: it does not.)
- E3 n/a: no history is both early-quiet and has Omega_DE today 0.6-0.8.
- Diagnostic (code/early_diag.py, not a rescue): quiet fraction 96% at alpha = 0.01, 55% at 0.02, 14% at 0.05; at those amplitudes the
  rms dark-energy fraction today is 0.02-0.09, vs 0.69 observed. The early universe and today's Lambda want alpha's ~15-50x apart.
Pause and analyse: the failure is the known "tracks the dominant density" property of everpresent Lambda (Ahmed et al. 2004, Barrow 2007),
here with the soup's untuned amplitude. Prior art: Zwane, Afshordi, Sorkin (2018) report a modified everpresent model that fits data for
some histories, so the rule (not the idea) is what failed. Candidate variants (budget 3): (1) ZAS-style model; (2) noise counted only on
links crossing the horizon (the v209 layer), which scales as area, not volume; (3) positive-only increments. Each must be pre-registered.
Status of v213: its order-of-magnitude match stands as arithmetic, but as a mechanism it is FAILED under the literal rule.

## v217 (pre-registered, code/hlinks_predeclared.md, SHA 54679530...): dark energy from links crossing the horizon - FAIL (variants 1-2 of 3)
Script code/hlinks.py, results code/hlinks.json. Ties dark energy to fork L (v209 links).
- H1 FAIL: square-root noise on N_L ~ 9e122 horizon links gives Lambda ~ N_L^-1/2 = 3e-62... (1e60x too big) or sqrt(N_L)/V4 = 5e-182
  (1e60x too small). Square-root noise works only on the 4-volume (v213), which v216 killed.
- H2: the only area rule with the right size is the full count (one unit per link): holographic dark energy, rho = 3 c^2 M_P^2 / L^2,
  L = future event horizon, c = 1 (bound saturated). Prior art (Cohen-Kaplan-Nelson 1999, Li 2004). Uses variant 2 of 3.
- H3 PASS: early quiet, Omega_DE = 1.2e-4 at z = 1090 (v216's killer is cured: the count follows the horizon, not the volume).
- H4 FAIL: CPL fit over z <= 2 gives w0 = -0.91, wa = +0.44. DESI DR2 (every data combination) prefers w0 > -1, wa < 0;
  vs DESI+CMB+DESY5 (-0.752, -0.86): -2.9 sigma in w0, +5.7 sigma in wa. Diagnostic c-scan 0.6-1.5: wa = +0.25 to +0.92, always > 0.
  Structural: holographic DE grows its share over time, so w falls toward today; DESI sees w rising toward today.
- H5 record: the rule also needs the FUTURE horizon (teleology); the soup has no account of that.
Pause and analyse: early-time quietness needs area counting; DESI's direction needs dark energy that is weakening now. Holographic DE
has the first and the opposite of the second. Caveat: DESI's preference is 2.8-4.2 sigma, not settled; if wa < 0 fades, H4 is revisited.
One variant left (budget 3). Candidates: ZAS-style everpresent model; or sign-flipping noise on the horizon count (the walk on links, not
volume) whose size is pinned by H3's area scaling. Do not spend it without a paper argument for why it would give wa < 0.

## Dark-energy line CLOSED (2026-12-09, after v217; paper hunt, no new claim)
Looked for any soup ingredient that is quiet early AND gives weakening dark energy now (wa < 0):
- volume noise (v213 rule): too loud early (v216 FAIL);  area count (holographic): quiet early, wrong direction (v217 FAIL);
- twist field as thawing quintessence: already reading B, FAILED in v205 (compact angle cannot roll far enough at c_gamma = 1);
- reading C's matter-pushed twist: coupling beta < 7e-7 (v211), energy exchange ~beta^2 ~ 1e-12 of rho_DE: cannot bend w;
- horizon (Gibbons-Hawking) emission: rho ~ H^4, ~1e-122 of rho_DE.
Verdict: the soup has no dark-energy mechanism. Lambda is an INPUT; v213's 4.0e-122 vs 2.9e-122 is an order-of-magnitude coincidence
(shared with Sorkin's argument), not a derivation. One variant held in reserve: revisit only if DESI's next release (DR3) moves wa toward
0 (then the v217 holographic count is back in play: it already passes early quiet) or if a new soup ingredient gives a paper reason for wa < 0.

## Orphaned runs identified (2026-12-09 audit, NOT a pre-registered result): code/ever2.py = Zwane-Afshordi-Sorkin model 2
- ever2.py implements ZAS 2017 model 2: Omega_DE(ln a) = tanh(G), G a Gaussian process with amplitude alpha and correlation mu;
  ever2_run.py fits DESI DR2 BAO + compressed CMB + Pantheon+ (cosmo.py), 4000 histories per (alpha, mu), best 10 refit in (wb, wc).
- Stored results (ever2_*.json, date and pre-registration unknown): best total chi2 1826-2910 across (alpha, mu) = (0.5, 1), (0.8824, 0.9804)
  x2 seeds, (0.8824, 3), (1.2, 0.5). BAO chi2 of the best histories 146-1354 for 13 DESI DR2 points (LambdaCDM typically ~10-15);
  SN 1471-1849. No LambdaCDM baseline was stored and the data files are not in this checkout, so the gap could not be re-measured.
- Reading: if these runs are sound, the ZAS route (DE1's held variant) already fails DESI DR2 BAO badly. Treat as a lead, not a result:
  to use it, pre-register a rerun with a LambdaCDM baseline on the same likelihood (needs the DESI DR2 BAO, Pantheon+ files restored).
- ever.py (ADGS model 1) and ever_run.py: alpha 0.05-0.1 gave 0 valid histories, alpha 0.2 gave 4/... valid with chi2 ~2900 - consistent
  with v216's finding that untuned grain noise is far too loud.

## v220 (pre-registered, code/zas_predeclared.md, SHA ef9af4d6...; code/zas.py, code/zas_par.py): ZAS everpresent Lambda - FAIL; DE1 fully closed
Data restored with code/fetch_data.sh (DESI DR2 BAO, Pantheon+; Planck 2018 distance priors in cosmo.py).
- Baselines (Z2, Z3): LambdaCDM chi2 = 1402.1 (BAO 11.7 for 13 numbers, CMB 1.7, SN 1388.7). CPL chi2 = 1395.5, w0 = -0.86, wa = -0.51
  (close to DESI's DESI+CMB+Pantheon+ -0.838, -0.62: the likelihood is sane).
- Z1 FAIL: ZAS model 2 (alpha 0.8824, mu 0.9804), 4000 histories (906 valid), best 10 refit in (wb, wc): best chi2 = 2251.0
  (BAO 400.9, CMB 0.2, SN 1849.8, h = 0.55). Delta chi2 = +849 vs the +6 pass line.
- The orphaned ever2_0.8824_0.9804_1.json is reproduced exactly (906 valid, 2250.95): that old run was sound; it just lacked a baseline.
Pause and analyse: a random dark-energy history good enough for DESI DR2 BAO is rarer than 1 in 4000 at these settings; ZAS's
2017 fit used older data and sampled realizations by MCMC, so a rare fitting history cannot be excluded outright - but the soup
gains nothing from a mechanism that needs that luck. Dark energy line DE1: all three variants spent (v216, v217, v220). Lambda is an input.
