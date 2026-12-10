# Core 3D model of the gyre (version 3, 2026-12-09 night, state at v220; versions 2 and 1 kept below for the record)

## V4. Charge and light from the grains (10 Dec 2026, v234-v244; adds to V3, supersedes nothing)
- Light-rotation prediction 0.209 deg needs a compact U(1): quantized charge, periodic twist (v234).
- On random points in space: angle-valued links -> light (one speed, two polarizations) and whole-number monopoles (v235); three-state
  links + ice rule -> Coulomb phase, free Coulomb charges; two states fail on random graphs (v236); uniform ring exchange -> massless
  isotropic photon, c = 0.557 sqrt(UK) per grain spacing (v237).
- On random spacetime events (the model's grains): Gauss's law is not imposed per event (each event has infinitely many links); it
  follows from gauge invariance of the action. Action = sum over causal triangles x < y < z of g(n') (1 - cos holonomy), with the
  derived integer-count weight g(n') whose Poisson mean is e^{-xi} P*(xi), P* = 1 - (9/5) xi + (7/10) xi^2 - (1/15) xi^3, xi = eps V(x,z).
  Averaged: exactly Maxwell for steady fields (v241b), on real sprinklings (v242), for waves with mild log running (v243b).
  Light operator averaged: exactly frame independent (v238d).
- Smoothing length l_k: per-event noise suggested >= ~1e-20 m (v239, v259), but noise averages down over a wavelength region as N^-0.47 (v260), so l_k >= ~1e-31 m suffices; allowed range ~1e-31 - 1e-19 m. Charge action less demanding (v244).
- Inputs remain: alpha (U/K or the triangle coupling; v261: alpha = 12.5 eps^3 / beta, a natural beta is incompatible with clean light, and SM matter cannot induce it (v262) - alpha is an input); the smoothing scale; Lambda; Koide phase (a loop flux of 0.6667 rad; ~2/9 but not exactly 2/9 if Q = 2/3 is exact, v264).
- Big picture (10 Dec): the snowglobe - our universe is a bubble, finite from outside, infinite and OPEN inside (Coleman-De Luccia
  geometry); no wrap-around. Prediction Omega_k > 0; kill: closed curvature (v248, problems/snowglobe.md).
  Layers: parent -> black hole (ledger overflow) -> child region in a separate part of the 2D sea -> our open bubble (v249 fork).
  The 2D boundary seen from inside is distributed: each observer's horizon (the glass) and every black hole horizon (the drains).
- Dark energy (interpretation, 10 Dec; problems/dark_energy_meaning.md): expansion = space emerging to balance 2D ledger and 3D bulk
  (Padmanabhan's holographic equipartition); Lambda = the capacity of our patch of the 2D sea (~1e122 cells). Not a derivation; Lambda
  stays an input. Black holes as the source failed (v254).
- Dark energy (interpretation, 10 Dec; problems/dark_energy_meaning.md): expansion = space emerging to balance 2D ledger and 3D bulk
  (Padmanabhan's holographic equipartition); Lambda = the capacity of our patch of the 2D sea (~1e122 cells). Not a derivation; Lambda
  stays an input. Black holes as the source failed (v254).

## V3. Version 3 summary (supersedes conflicting lines in sections 0-7)
Bookkeeping only: collects results v207-v220 already in the registry; no new principle.
- **Grains** = random spacetime events (causal set, Poisson density ~1 per Planck 4-volume), not a crystal or the layer's bits
  (v207, C19). Reason: a rest-frame grain medium breaks Lorentz symmetry through loops (Collins et al. 2004); random events do not.
  Section 1's "a = 2 Planck lengths, bits of the 2D layer" is replaced.
- **Matter** unchanged from version 2: baryons = Skyrmions of a unit 4-vector field, pions = ripples, odd-B knots fermions (FR);
  leptons = ordinary point fields; hierarchy = QCD running with alpha_s ~ 1/49 at the grain scale (C16, C17).
- **Gravity** = GR in its 3+1 form: rulers (spatial metric), clocks (lapse) and the flow of space (shift; the river model). Rulers +
  clocks alone fail preferred-frame tests (v208); with flow it is GR. Consistent, not predictive (C20). Replaces section 5's first rule.
- **2D layer** = horizon counting (area law, horizon physics), not particles (v193, D1). Fork LH1 DECIDED (user, 2026-12-09): the
  layer is a honeycomb of three-state grains (branch H), spacing 2 sqrt(ln 3) l_P = 2.096 l_P (C22). It predicts black-hole area steps
  of 4 ln 3 Planck areas (v218); LISA / Einstein Telescope tidal-heating data can kill it, which would revive branch L (causal links).
  The bulk grains stay random spacetime events. Neither branch escapes fermion doubling for free (C21), so chirality (R3) stays open.
- **Dark energy = an INPUT** (DE1 closed, all 3 variants spent): grain-count noise swamps the early universe (v216); horizon-link
  counting is quiet early but evolves opposite to DESI (v217); the published everpresent-Lambda model fails DESI DR2 + Planck +
  Pantheon+ by delta chi2 = +849 (v220). v213's 4.0e-122 vs 2.9e-122 is an order-of-magnitude coincidence (Sorkin's), not a derivation.
- **Light rotation** (O1): beta = alpha/2 = 0.209 deg from one full twist (v197). Reading A (one late wall, carrier field f < 1e16 GeV,
  m ~ 1e-33 eV, an input, v203-v206) vs reading C (matter pushes the twist, reionization/CMB ratio 0.30, v210-v214). Data: ACT DR6
  0.204-0.215 deg (0.1 sigma), ACT+Planck 0.277 (1.2 sigma). LiteBIRD separates A from C at ~3-4 sigma (v219).
- **Quarks**: quarks and gluons are ordinary bulk fields (QCD); a baryon knot (Skyrmion) is their bound state seen from outside (Witten
  1983). Quark masses, charges and mixing are inputs; the three-state Koide rule does not reach them (v226).
- **Big picture (2026-12-09)**: a parent black hole's torsion bounce makes the bubble (v225, consistent). Its horizon is the 2D ledger, a
  three-state honeycomb that counts information and fixes the interior's total budget; the 3D interior runs autonomously on its own laws
  (F3, v223) and makes new ledger wherever it forms horizons of its own. Entanglement is accounted on the ledger (minimal cuts, v129) but
  carried by ordinary bulk quantum mechanics.
- **Open hypothesis, not adopted**: "dials inherited, grid fixed" - the continuous inputs (alpha, alpha_s at the grain scale, Lambda) pass
  through the bounce; the three states and grain spacing do not change. Lambda <-> parent mass is only an identity (v227); with any
  mutation, inheritance implies Smolin's selection and its strained neutron-star prediction (v228).
- **Inputs** (not derived): alpha (v201), Koide phase 2/9 (v202), twist field stiffness and mass (v206), Lambda (DE1), alpha_s at the
  grain scale (C17).
- **Predictions carried** (each with a named decider): 0.209 deg (ground CMB, now); reion = rec (A) or ratio 0.30 (C) (LiteBIRD);
  black-hole area step 4 ln 3 if H (LISA/ET tidal heating); Koide Q = 2/3 for charged leptons from three-state grains (weak lead, v199;
  fails for quarks and neutrinos; depends on branch H); no first-order Lorentz violation from the grains.

Purpose: one written model that every 3D test uses, decided on paper before any further simulation. Each ingredient
has a reason and a known-physics check. Status labels: ADOPTED (used in tests), PROPOSED (needs the user's sign-off),
OPEN (unknown).

## 0. Version 2 summary (supersedes conflicting lines below)
- Field: U, a unit 4-vector (SU(2)) at the knot scale. Baryon number B = degree of U. The unit 3-vector n = U sigma_3 U^dagger is its Hopf projection;
  light (Ranada F) is still built from n.
- Energy: Skyrme form, stiffness f_pi^2 term + Skyrme (light-like) term 1/(e^2); knot size ~ 1/(e f_pi). Ripples = the three pions.
- Gap: the pion mass (140 MeV) replaces the weak-gap window (v190: natural ripples are allowed only at ~1 fm).
- Spin: fermions via Finkelstein-Rubinstein (allowed for SU(2) targets; Auckly-Speight 2006).
- Hierarchy (R4, closed as consistent): proton/Planck = QCD running (C17); one input, alpha_s ~ 1/49 at the grain scale.
- Leptons: ordinary elementary fields (v191, v192). The 2D layer supplies counting (bits, hologram rule) and horizon physics, not particles (v193, D1); layer-origin claims v143/v145/v146 are consistent, not derived.
- Failable predictions carried: three pion-like ripples per baryon field (pass, known); odd-B knots are fermions; no first-order
  Lorentz violation from the grains (v193). Withdrawn: max-density limit and final-horizon requirement (counting rule demoted, v195-v196).

## 1. Two scales, kept apart
- **Grain scale a** (bits of the 2D layer, a = 2 Planck lengths). Grains set symmetry, counting and the cutoff. Their
  density is invisible (principle 5); their flow is not. ADOPTED.
- **Knot scale L** (particles). Real knots: the proton is L/a ~ 10^19.4 grains wide; leptons are smaller than 10^15.9 grains (LEP; v188). All 3D simulations
  of knots work in this continuum regime: the simulation grid is a numerical device, NOT the grains, and must resolve
  the knot's core with >= 10 points. PROPOSED (this rule would have prevented v178-v180).

## 2. Fields at the knot scale
- **n**, a unit 3-vector (twist direction of the medium). Particles are knotted textures of n; the Hopf charge Q counts
  them. Reason: the gyre's knots are pi3(S^2) textures (earlier compat step). Check: Faddeev-Niemi knots exist and are
  stable (Battye and Sutcliffe 1998; gyre knot/knot.py 4 Dec reproduces E = 1.204). ADOPTED.
- **Light**: the field strength F_ij = n . (d_i n x d_j n) (Ranada). Not an extra field: built from n. Its line linking
  counts photons (C12). ADOPTED.
- **The 2D layer** lives on horizons (principle 2), not in the bulk model; it supplies the quantum rules (linearity v146,
  Born rule v145, spin-1/2 v143). ADOPTED.

## 3. Energy at the knot scale
E = integral [ (f^2/2) |d n|^2 + (1/(4 e^2)) F_ij F_ij + V(n) ]
- **Stiffness f^2**: pulls knots inward. ADOPTED.
- **Light 1/(4 e^2) F^2** (the Faddeev-Skyrme term): pushes knots outward; balances stiffness (Derrick), so knots have a
  definite size L ~ 1/(e f) and energy ~ f/e, with the Vakulenko-Kapitanskii lower bound E >= c |Q|^(3/4) f/e. ADOPTED.
- **Gap V(n)**: ADOPTED weak but nonzero (user, 2026-12-09). Without any gap, the field's two small ripples would be
  massless and act as two extra long-range forces (they are not light: a small ripple carries no twisting F at first
  order), which fifth-force searches exclude. With a gap, the ripples have a mass m_s and their force is short-range.
  Window: m_s above a few meV (fifth-force limits; exact bound depends on their coupling to knots) and far below the knot
  scale (MeV-GeV), so the gap never sets knot size. Predicts a short-range force between knots with range 1/m_s.
  The 1D chain's gap (K/U = 20.46, hypercharge link) is a 1D modelling device, not the 3D gap.
- (earlier wording) Gap PROPOSED to be absent or very weak in 3D. The 1D chain needs a gap to have kinks; 3D knots do not, and
  v180 showed a grain-scale gap crushes knots to ~6 grains. If a gap exists, it must be weak: V << f^2 e^2 (so it does
  not set the size). The 1D chain's K/U (and its hypercharge link) is then a 1D device, not a 3D property.
- **Time**: kinetic term (f^2/2c^2)|dn/dt|^2 + light's electric part; light speed c. Moving knots contract correctly
  (v174, 1D). ADOPTED.

## 3b. ADOPTED change after v190 (decision delegated to Claude by the user, 2026-12-09 17:20; flagged)
The weak-gap window fails the fifth-force check at natural coupling; the knot's ripples must be the pions. An S^2 field has 2 ripple modes,
nature has 3. Adopted: baryons are Skyrmions of a unit 4-vector (S^3) field (Skyrme model, C16); Hopf structure enters through the Hopf map.
Then the hierarchy is QCD's running coupling (C17), with alpha_s ~ 1/49 at the grain scale as the one open number.

## 4. What the hierarchy question becomes
**Correction (v188, 2026-12-09):** the electron cannot be a Compton-size knot (LEP: radius < 2.8e-19 m, i.e. < 10^15.9 grains).
The hierarchy target is the proton (0.84 fm, 10^19.4 grains). Lepton masses are not hbar c / L; they need a light mode on a small
knot (see the zero-mode result) and move to R2/R3. Hologram counting (v183) matches the scale only to an order of magnitude; with natural factors it fails (v196). Hierarchy = QCD running (C17).

L/a ~ 1/(e f a). Knots 1e19-1e22 grains wide require e f a ~ 1e-19 to 1e-22: the stiffness f (or the light coupling e)
must be tiny compared with the grain scale. This is the same question as gravity's weakness (G m^2 / hbar c) and particle
masses. OPEN; next main thread (R4).

## 5. Effective rules taken from earlier work (consistent, not derived)
- Gravity: two linear fields (compression sets rulers, tension sets clocks) reproduce single-body GR (v173, v174).
- Light emitted by the wave layer (K2); knotted photons give E = n hbar omega (K2 candidate 3).

## 6. Open items
1. The hierarchy (f a, e). 2. What fixes e (the fine-structure constant; target: twist charge screened to 0.303).
3. How Hopf charges map to Standard Model charges and three generations. 4. Chirality (weak force).
5. The size of the weak 3D gap (m_s) and the strength of its short-range force between knots (fifth-force check).

## 7. Working rules while this draft is open
- No new framework principle unless it comes with a written prediction it could fail (moratorium, user 2026-12-09).
- Every simulation is preceded by a written scale/resolution kill test.
