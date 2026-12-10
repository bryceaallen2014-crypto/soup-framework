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
