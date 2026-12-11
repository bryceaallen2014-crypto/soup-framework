# CF1: what the strong force is in Gyre; can the twist medium confine colour? (opened 10 Dec 2026)

## Answer recorded (user question, 10 Dec 20:50)
In V5 the strong force is ordinary QCD, borrowed (v226, C17). The 2D three-state ledger lives on horizons and counts information
(D1, F3); particles do not sit on it, so a quark is not pinned to a lattice site. Pulling a quark stretches a gluon flux tube
(energy ~ sigma L, sigma ~ 0.19 GeV^2); when the stored energy exceeds a quark-antiquark pair's, the tube breaks into colour-neutral
hadrons. In the knot picture, baryon number is the knot's degree (no fractional knot = no free quark); energy goes into pion ripples
(the new quark-antiquark pairs) or knot-antiknot pairs. The ledger is not strained (Bekenstein room ~46 bits for 1 GeV in 1 fm).

## v290 (pre-registered paper kill checks, code/confine_predeclared.md, SHA on file; code/confine.py, confine.json)
- C1 compact abelian confinement: coupling ordering works (alpha_em 0.0073 < alpha_c 0.079 < alpha_s ~0.5 - light Coulomb, a strong
  sector confined), but an abelian sector has no N-ality: it cannot hold three quarks at a Y. FAIL (structural).
- C2 Z3 centre vortices from three-state grains: grain-density vortices give sigma ~5e37 GeV^2 (2.6e38 x too big). FAIL. A realistic
  vortex density needs QCD's own running - borrowed.
- C3 twist-field strings: even at the smallest allowed twist scale (f ~ 1.8e9 GeV) the tension is ~1e21 GeV^2 (5.5e21 x). FAIL.
- C4 colour horizon (Castorina, Kharzeev & Satz 2007): string breaking as Unruh tunnelling through a colour horizon gives
  T = sqrt(sigma/2 pi) = 176 MeV vs the QCD crossover 156.5 MeV (+12%). PASS - consistent, borrowed. Gyre reading: the colour horizon
  (~1.1 fm) would be one more "glass" with a ledger, but with Planck-area cells it holds ~1.4e40 cells: no visible Gyre effect.
Pause and analyse.
- Diagnosis: nothing in the twist medium sets a QCD-sized scale. Every Gyre-native candidate either lacks the SU(3) structure (C1) or
  carries a Planck-to-intermediate scale off by 1e21-1e38 (C2, C3). The scale ~0.44 GeV comes only from QCD's running (C17).
- Possible fixes: a colour-horizon ledger with cells of size ~1/sigma (not Planck) would make C4 Gyre-specific - a NEW principle,
  so it needs a failable prediction first (e.g. a discrete step in string-breaking spectra); not adopted.
- Questions for you: record C4 as Gyre's picture of string breaking (interpretation only), or pursue the colour-horizon ledger idea?
- Decision: the twist medium does not confine on its own; confinement stays borrowed QCD.

## v291 (pre-registered paper test, code/colourledger_predeclared.md, SHA on file; code/colourledger.py): colour-horizon ledger - REJECTED
Idea: give the colour horizon (v290 C4) a three-state ledger with cells of area c/sigma instead of Planck area.
- L1: cells per colour horizon N = 2/c exactly - sigma cancels (checked for sigma 0.16-0.22 GeV^2). But nothing fixes c: the gravity
  rule uses 1/(4G) and the colour horizon has no entropy-per-area law. A1 FAIL (c would be fitted).
- L2: temperature 174-176 MeV = the borrowed Castorina-Kharzeev-Satz value. No new content.
- L3: capacity 2 ln 3 = 2.20 nats (c = 1) vs a light flavour choice 0.99 nats (with strangeness suppression), or 2.38 nats with spin.
  Near-coincidence noted, NOT counted: binding only for a chosen c.
- L4: total entanglement entropy is not capped (more breaks at higher energy) - no clean failable statement vs DIS data.
Pause and analyse.
- Diagnosis: the colour-horizon ledger adds a free cell size and reproduces the borrowed temperature; every candidate either needs c
  fitted or makes no prediction beyond standard hadronization. It fails the moratorium.
- Possible fixes: a derivation of c (an entropy-per-area law for colour horizons) - none known; would be a research project.
- Questions for you: none blocking.
- Decision: idea rejected, not adopted. CF1 can close with C4 (colour horizon) as interpretation only.

## Context (user question, 10 Dec 21:12): does any model derive quarks and the strong force?
Recorded answer: the FORM of the strong force follows from local SU(3) symmetry, and lattice QCD derives the proton from it; anomaly
cancellation fixes hypercharges (charges in thirds with three colours). Not derived anywhere: why SU(3), why three colours, why quarks,
masses, generations, theta ~ 0. GUTs, strings, noncommutative geometry, preons try - none settled. Emergence (Wen-Levin) is closest to Gyre.

## v292 (pre-registered paper scoping, code/emergsu3_predeclared.md, SHA on file; code/emergsu3.py): emergent SU(3) - NOT VIABLE
- K1 FAIL: emulating SU(3) needs >= ~10.1 bits per link (1080-element crystal-like subgroup); a three-state link holds 1.58 bits (6.4x short).
- K2 split: the Z3 route (exactly three states = SU(3)'s centre) gives N-ality and a genuine Y-junction (three units of Z3 flux fuse to
  zero) - structural PASS, and the closest thing Gyre has to its quark-Y picture. But 4D Z3 has a first-order transition: no tunable
  long correlation length, so the confining scale stays at the grain scale (v290: 2.6e38 x) - FAIL.
- K3 FAIL: a qutrit cannot be a colour-singlet site of three fermionic partons (site dimensions 1, 4, 10, 20, ... never 3).
- K4 FAIL without the v224 chirality bill (v268).
Pause and analyse.
- Diagnosis: three states per grain is enough for light (U(1), v236) and for colour's centre (Z3: N-ality, Y-junctions), but not for
  SU(3) itself, its running, or its scale.
- What a future principle would need: >= ~10 bits per link (or a continuous internal space), a tunable continuous transition (for
  asymptotic freedom and a QCD-sized scale), and the chirality bill. None is in Gyre now.
- Questions for you: none blocking.
- Decision: SU(3) stays borrowed. Recorded as an interesting partial: Gyre's three states naturally give the Z3 centre and Y-junctions.

## CLOSED (user, 11 Dec 2026 00:45)
CF1 closed: the strong force and confinement are BORROWED QCD. The twist medium cannot confine (no N-ality; strings 1e21-1e38x too
stiff; v290); a colour-horizon ledger has no failable prediction (v291); SU(3) does not emerge from three-state grains (v292).
Recorded leads, interpretation only: string breaking as Unruh tunnelling through a colour horizon (Castorina-Kharzeev-Satz; T 176 vs
156.5 MeV); a Z3 Y-junction from three-state grains (N-ality and junctions, but first-order and grain-scale).
