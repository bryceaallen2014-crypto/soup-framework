# Sea picture: handoff for a new conversation (13 Dec 2026, 14:00 CT)

## Read in this order
1. This file.  2. sea/CORE.md (the picture's claims S0-S4a and the fixed checklist).  3. sea/LADDER.md (energy ladder).
Open Gyre files (START_HERE.md, CORE_MODEL.md, claims/registry.yaml, problems/*) only when a task needs a past result.

## Status
- GYRE IS PAUSED at v349 (user decision, 13 Dec 13:15). Its 224 registry entries and 298 passing tests are a reference library:
  borrow results and constraints, do not extend Gyre unless the user asks. Summary doc and whiteboard map are NOT updated past ~v333
  (v334-v349 and the Sea picture are missing from them).
- New line: the Sea picture, built from the 2D sea upward along one energy scale (user-led). Claims so far (user's words in CORE.md):
  S0 the sea (static 2D information; every possible particle in every orientation, perfectly joined, no barriers; working
  assumption ORDERED, not scrambled - scrambled bits encode a black hole, Gyre v336); S0a particles differ only by energy (dips) and
  harmonics (full vibration pattern: mass, charge, spin, colour, handedness); S1 energy scale from the 2D sea to the 3D world; S2 dips
  and thresholds; S3 harmonics; S4 faces of one force; S4a anatomy of a dip (depth = total energy; structure = strong force / Higgs;
  surface = electromagnetism; retuning = weak force).
- Gyre results the Sea picture must respect (already in CORE.md): particles need a continuous family of equivalent states, not three
  separate ones (v345); dips attract by TOTAL energy (v346, Ti/Pt); the forces do not meet at the grain scale in the Standard Model and
  a gauge-blind ledger cannot fix that (v348-v349); plus the fixed checklist (equal free fall 1e-15, gravity at light speed, pairs
  above thresholds, Bell, proton > 2.4e34 yr).

## First Sea test done
SEA-T1 s4a_radii (pre-registered 64214e8): single dips INCONCLUSIVE (proton pass, pion straddles, kaon untested; consistent, not
distinctive); universal reading FAIL (neutron-rich nuclei). Result: sea/s4a_radii_result.md. S4a scope DECIDED: fix (a), per dip; SEA-T1 closed.
S4c (user, 13 Dec): the medium never moves (no spin/orientation/position, even in time); knots zip through it; space pulls
equally on a knot from all sides; formation = impact in water. Translated in CORE.md (no rest frame -> Lorentz invariance;
dislocation 'zipper' with Lorentz-like contraction; attraction from shared strain). Visual: sea/visuals/space_around_knot.html.
S4d (user, 14:35): gravity = DIPS (2D sea raised into 3D, locked behind the barrier) remerging like vortices; knots don't
attract; stateless -> equal free fall. Translated in CORE.md (equivalence principle, same-signed dips, Bjerknes/Jacobson/Verlinde
precedents). Open: why gravity is ~1e-38 of the strong force -> leak brainstorm (sea/leak_brainstorm.md): alpha_G = (m_p/M_Pl)^2; proton mass
is grain x exp(-2pi/(b0 alpha_s)) (standard); Sea prediction only if it derives 1/alpha_s(grain) = 52 +- 0.8.
SEA-T2 hunt52 (2170008): FAIL - family A (k pi^n) misses; family B hits but hits anything (P_chance 1.00). Needs a mechanism.
S4e (user, 15:01): ghost particle and dip balance; lock at the outer base; base width = strength. Translated: bag-model balance +
1/alpha_s(grain) = (b0/2pi) ln(R_base/l_grain) (~50-64 for R_base ~1 fm). Open: derive the sea pressure B (fixes R_base in grain units).
S4f (user, 15:49): sea pressure = the 2D-3D transition, uniform, incompressible; dips are its only motion. Translated: p = -rho
tension; only pressure DIFFERENCES act (unimodular-gravity analogue); no longitudinal waves (light, GWs transverse). Candidate
standing prediction: no breathing/longitudinal GW modes. B ~ (grain x leak)^4 within 5x; not derived.
S4g (user, 15:55): energy forms passing dips (streaks, ripples) that settle back; past threshold a matching new particle forms.
Translated: virtual vs real particles; vacuum polarisation, Lamb shift, g-2, Casimir; dynamical Casimir, Schwinger. Constraint:
Holometer (no Planck-scale position jitter).
S4h (user, 16:11): gravity only from settled knots (tension of a pinned knot). Literal reading CONFLICTS with checklist (light,
binding and kinetic energy gravitate). Proposed S4h' (net-tension rule): knots are the only source of real tension;
light = tension shed by knots; gravity = net tension (pinned/shared/carried/shed). E=mc^2 bookkeeping check passes (4e-7).
Tension gravitates repulsively -> dark-energy sign. Awaiting user confirmation. Visuals: auto-turn now off by default (user).
S4b (user, 13 Dec): regolith - EM on top grading to strong force below, one thing split by an energy barrier; dips are helical
knots; strong force = the lock at the dip wall; only activation energy moves between states. Recorded in CORE.md with translation.

## Open next steps (as offered to the user)
1. Barrier brainstorm done (sea/barrier_brainstorm.md): hypothesis H1 (only grain-scale + sphaleron locks) predicts tau_p ~1e43-1e48 yr and Dirac neutrinos (no 0nubb). Awaiting user: pre-register H1 as standing prediction SEA-P1? Why is the knot invariant B - L?
   3D knot visual built: sea/visuals/knot_3d.html (published artifact "Knot in the sea": https://claude.ai/artifact/WUd9zscXCUdRZHLtqARWFB).
2. Rung 1 of the ladder: how a perfectly symmetric, identity-free sea makes its first choice, which patterns that allows, what it
   predicts.
3. Check the particle list against S0a: every known particle = a dip + whole-number vibration pattern.
4. Optional: refresh the summary doc and map (behind by v334-v349 + Sea).

## Method (carried over from Gyre)
Brainstorm on paper first. When something becomes testable: pre-register (SHA-256 to code/soup_predictions_SHA256.txt), commit and
push BEFORE computing, run, record. For Sea claims keep records in sea/ (a registry can be added when the first test exists).
Commit messages end with the Co-Authored-By and Claude-Session lines used throughout the repo.
User's update format: results; "pause and analyse" after any failure (diagnosis, possible fixes, questions, decision); "to finish
this thread"; numbered next steps; numbered options for what to do next.
