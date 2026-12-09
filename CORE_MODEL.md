# Core 3D model of the soup (version 2, 2026-12-09 evening: Skyrme upgrade adopted under delegation; version 1 kept below for the record)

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
  them. Reason: the soup's knots are pi3(S^2) textures (earlier compat step). Check: Faddeev-Niemi knots exist and are
  stable (Battye and Sutcliffe 1998; soup knot/knot.py 4 Dec reproduces E = 1.204). ADOPTED.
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
