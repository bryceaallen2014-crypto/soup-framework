# SG1-derive kill test: can the soup itself produce two adding gravity fields? (paper, 2026-12-08 23:25)

## Constraints
- Gravity is long-range (1/r): it needs a gapless (massless) channel in the medium.
- It must change rulers and clocks (the medium's K, U, I or link geometry), and it must be universal and attractive.
- Grain density is invisible (PRINCIPLES.md 5), so a uniform density response cannot carry it.

## Result 1: the knot chain alone cannot do it -> FAIL (missing ingredient)
- The twist field theta has a gap (omega0): a static disturbance around a knot dies off as exp(-r/w). Short-range.
- The grain spacing responds to energy (the old "fold", a = 1 + c e/K), but uniform spacing changes cancel out of all
  observables (principle 5). Invisible.
- The emergent photon (v76 Coulomb phase) is long-range but spin-1: like charges repel, so it cannot be universal attraction.
- So the chain has no channel for gravity. The old one-field exponential law came from a postulated scalar response,
  which is why it had only one field.

## Result 2: a candidate ingredient already exists in the soup -> the grain network's SHEAR elasticity
- Uniform compression is invisible, but shear (direction-dependent stretching of links) is not: it makes light speed and
  ruler length depend on direction, which is what a gravitational field does. Shear waves in a solid are gapless and
  tensor-like (two transverse polarizations).
- Literature: Kleinert's world crystal (1987) gets Einstein gravity from defects in a Planck-spacing crystal with
  second-gradient ("floppy") elasticity; Kleinert and Zaanen (2004) get the correct 1/R forces from an ORDINARY crystal
  whose dislocations have proliferated (a "nematic" world crystal), which also explains why spacetime has no torsion;
  Zaanen, Balm, Beekman (2021) develop "crystal gravity" further and stress that it breaks Lorentz symmetry at the
  lattice scale (feeds R5).
- Fit with the soup: the earlier packing test found the soup's grains jam into randomly oriented hexagonal patches
  (86% locally crystalline), i.e. a polycrystal full of grain boundaries = dislocation arrays. That is the kind of
  dislocation-rich crystal Kleinert and Zaanen need. Knots as defects match their "matter = defects" picture.
- Weinberg-Witten (1980) forbids an emergent massless spin-2 graviton in a Lorentz-invariant theory with a conserved
  stress tensor; crystal gravity (lattice-scale symmetry breaking) and holographic emergence (graviton in a dimension the
  2D layer lacks) are both recognised ways around it, and the soup has both.

### Pause and analyse (Result 1 failure)
- **Diagnosis:** missing ingredient (no gapless channel in the chain).
- **Possible fixes:**
  1. *Crystal route:* gravity from shear elasticity of the dislocation-rich grain packing (Kleinert-Zaanen). Kill test:
     (a) is the soup packing's dislocation density high enough to count as "proliferated"? (b) does its shear modulus with
     grain spacing 2 l_P give Newton's G within a factor ~10 (no tuning)?
  2. *Bit-density route:* keep Jacobson's thermodynamic derivation from the 2D sea's bit density (already used; passes
     by construction, gives no new prediction).
  3. *Stop deriving:* keep the two-field rule as an honest translation ("consistent, not derived").
- **Question for the user:** pursue the crystal route (fix 1)?
- **Decision:** pending.

## Repulsion-looks-like-attraction check (user, 23:23)
- Push gravity (Le Sage): FAIL (drag on orbits, heating, gravitational shielding not observed). Dropped.
- Pulsating bubbles (Bjerknes; in-phase attract): FAIL for knots with their own clocks (electron and proton rhythms differ
  1836x, so the attraction averages to zero). Fix 1 = shared pulse (below).
- Residual-tension attraction: same as the crystal route (fix 2).

## Fix 1: shared pulse / steady sources (paper, 23:30) -> FAIL
- Steady sources (knots emit soup at a constant rate Q = k m) attract each other in an incompressible medium (Lagally
  force F = rho Q1 Q2 / 4 pi r^2): universal, 1/r^2, and masses add. If the emitted volume drives cosmic expansion, the
  medium's inertial density comes out at Omega_m^2/6 = 1.6% of critical density (finite, natural). BUT a source moving
  through the medium feels a thrust rho Q V along its motion, so orbits would grow at ~2e-11 per year, vs planetary
  ephemeris and lunar laser ranging limits ~1e-13 per year: FAIL by ~100x (order of magnitude; assumes the medium's
  rest frame ~ the CMB frame and that creation drives expansion).
- Shared high-frequency pulse: no average thrust, but pulsating bodies radiate into a compressible medium (power
  G m^2 omega^2 / c); keeping Earth's loss below its internal heat needs a period longer than ~82 years, which then acts
  as steady (thrust returns). In a perfectly incompressible medium nothing radiates, but then the attraction acts
  instantly, contradicting gravitational waves travelling at light speed (GW170817, 1e-15). FAIL (squeezed).
### Pause and analyse (fix 1)
- Diagnosis: wrong mechanism (hydrodynamic source forces carry either a velocity thrust or instant action/radiation).
- Possible fixes: none found that is not tuning (a medium incompressible for some effects but not others).
- Decision: drop; recorded as a historical-type attempt (Bjerknes 1870s, Riemann's aether sinks).

## Fix 2: crystal route kill test (b): does stiffness give Newton's G? (paper, 23:30) -> PASS weakly (consistency)
- Dimensional estimate for a world crystal: 1/(16 pi G) ~ eps / a^2 in Planck units (eps = dimensionless shear
  stiffness). With the soup's grain spacing a = 2 l_P, the measured G needs eps ~ 0.08: an order-one number, no
  enormous hierarchy (the Sakharov route missed by 1e34-1e62).
- Not a prediction: a = 2 l_P was itself fixed from G (bit density). A real prediction needs eps from the soup's own
  microscopic stiffness (K/U = 20.46 in grain units) converted to physical units.
- Next for the crystal route: kill test (a) (dislocation density of the packing), then derive eps from the chain stiffness.

## Crystal route item 2: is the soup's packing dislocation-rich enough? (paper, 23:40) -> FAIL classically, PASS (conditional) with zero-point motion
- Data: the 2D sea's bits jam (phi_J = 0.867) into randomly oriented hexagonal patches, 86% locally crystalline: ~14% of
  grains sit in defect environments, mostly in patch boundaries (dislocation walls). (Positions file not in the package;
  numbers from the log.)
- Classically this FAILS the Kleinert-Zaanen requirement: in a jammed packing the dislocations are frozen into walls and the
  packing is a rigid solid; "proliferated" means mobile, condensed dislocations that remove long-range shear rigidity.
- With quantum zero-point motion (Lindemann rule: a crystal melts when rms jiggle exceeds ~0.1-0.15 of the spacing):
  grains of mass m at spacing 2 l_P jiggle by sqrt(m_P / 4m) of the spacing: 0.50 for m = m_P, 0.15 for m = 11 m_P.
  Grains lighter than ~10 Planck masses are quantum-melted, so dislocations proliferate. In 2D the phase with free
  dislocations but bound disclinations is the hexatic phase (KTHNY), which matches what crystal gravity needs
  (curvature sources stay bound). CONDITIONAL PASS: grain mass below ~10 m_P; Lindemann is a rule of thumb; this is the
  2D sea, while gravity acts in the 3D bulk (needs the same check in 3D).
### Pause and analyse (classical failure)
- Diagnosis: wrong phase assumed (classical jamming freezes defects); the missing ingredient is zero-point motion.
- Fixes: (1) quantum-melted packing (above; conditional pass); (2) thermal melting at the flash (temperature high early,
  freezing later would leave gravity changing with time: constrained by G-dot limits); (3) floppy elasticity instead of
  proliferation (Kleinert 1987). Decision: carry (1) forward; the 3D check and the grain mass are needed.

## Crystal route item 3: derive the stiffness factor 0.08 from the soup (paper, 23:40) -> INDETERMINATE (missing ingredient)
- The knot chain's K (= 20.46 U) is the stiffness of the TWIST field, not the grains' positional (shear) stiffness, which
  is what crystal gravity uses. The soup model has no positional stiffness in physical units yet.
- Rough, unscored indication only: if shear stiffness ~ K and U is set by knot formation near T ~ 1e17 GeV
  (v114 rough estimate; knot mass 73.45 T, 72 U per knot), then U ~ 0.008 E_P and eps ~ 0.17 vs 0.08 needed (factor ~2).
  Three loose assumptions; NOT claimed.
### Pause and analyse (indeterminate)
- Diagnosis: missing ingredient (grain positional stiffness and grain mass in physical units).
- Fixes: (1) add a grain contact stiffness tied to the jiggle energy U and fix U independently (from the knot formation
  scale, registered); (2) get the stiffness from the 2D bit picture (one bit per 2 l_P) via the area law; (3) park.
- Decision: pending the user.

## Item 3, both fixes (user: "fix both then decide", 23:45)
Mapping used (order-one factors uncertain by ~2): grain contact stiffness ~ U/a^2 -> shear modulus ~ U/a^3 ->
eps = U a in Planck units; with a = 2 l_P, eps = 2U (U in Planck energies). Needed eps = 0.080.
- **Fix 1 (U fixed independently):**
  - U = zero-point energy of a grain at the lattice's top frequency c/a: U = 0.25 E_P -> eps = 0.50 (6.3x too stiff). FAIL.
  - U from the knot setting temperature (v115: T_set = 3.9e17 GeV, knot mass 73.45 T, 72 U per knot): U = 0.033 E_P ->
    eps = 0.065 (0.82 of needed). PASS within the factor-2 mapping uncertainty, BUT circular: T_set came from the knots
    surviving their own gravity fold, which used the measured G. So this is a self-consistency loop (G in -> G back
    within ~20%), not a prediction.
- **Fix 2 (stiffness from the 2D bit picture):** the bit spacing 2 l_P was fixed from G via the area law (1/G = 4 x bit
  density), so the stiffness it implies returns G by construction. Circular; adds nothing.
- **Insight (why every route is circular):** in any theory where gravity emerges from grains, G in Planck units only
  restates the grain scale. The non-circular target is a dimensionless ratio between particle masses and the grain scale:
  the gravitational coupling alpha_G = G m^2 / hbar c (proton 5.9e-39, electron 1.75e-45). In the soup that is the
  knot width in grains: ~6.5e18 for the proton, ~1.2e22 for the electron, i.e. stiffness ratios K/U ~ 4e37 and 1.4e44
  instead of the toy's 20.46. Predicting gravity's strength = explaining why particles are so much wider than grains
  (the hierarchy problem).
### Pause and analyse
- Diagnosis: wrong target. G in Planck units cannot be predicted by an emergent model; only alpha_G (mass hierarchy) can.
- Possible fixes: (1) retarget: derive the knot width in grains (K/U) for the electron/proton from the soup (joins R2/R4,
  particle masses); (2) keep fix 1's self-consistency as a recorded check.
- Decision (recommended): best candidate = fix 1 via T_set as a self-consistency check (recorded, not claimed); close the
  gravity derivation as "consistent and self-consistent, not predictive"; move the real target (alpha_G, K/U hierarchy)
  to the particle-mass program (R4).

## Thread closed (user, 23:44): consistent and self-consistent, not predictive. alpha_G target moved to R4.
