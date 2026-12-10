# R2: charge - and why 0.209 deg needs it (lead L-a of the v233 sheet)

## v234 (pre-registered, code/defects_predeclared.md, SHA in soup_predictions_SHA256.txt): charges as defects of the twist medium - PARTIAL
Disclosure: literature searches ran before the pre-registration.
Why: beta = n alpha/2 needs the twist angle to be periodic; in U(1) gauge theory that holds only if charge is quantized.
- D1 FAIL: the continuum twist-only medium of v231 allows static compression of any size, i.e. any charge density. No quantization.
- D2 PASS (standard): if the gauge field is an ANGLE living on a discrete structure (compact U(1)), charge is quantized automatically,
  magnetic monopoles exist, theta is periodic and the Witten effect follows (monopoles bind charge theta/2pi).
- D3 conditional: 4D Z_N link gauge theory in its standard form has a photon (Coulomb) phase only for N >= 5 (Elitzur-Pearson-
  Shigemitsu 1979; Ukawa-Windey-Guth 1980), so three-state links fail as written; Villain-type deformations have a Coulomb phase for any N
  (arXiv:2401.04800). Three states survive only in such a form.
- D4 PASS: quantum spin ice is a working example. Two-state spins on a pyrochlore lattice, with the local "ice rule" (2-in-2-out = Gauss's
  law), give an emergent COMPACT U(1): photons, electric charges as ice-rule-violating defects (3-in-1-out), magnetic monopoles, and
  possible theta terms with the Witten effect (Naik, Hallen, Laumann 2025; Pace, Castelnovo, Laumann 2021).
- D5 costs: (1) spin-ice light lives on a lattice and is not Lorentz invariant - the gyre would need an ice rule on RANDOM events
  (unknown); (2) the emergent alpha of spin ice is large (Pace et al.: "the emergent fine structure constant of quantum spin ice is
  large"), so alpha stays an input; (3) the gyre's bulk grains (random events, v207) currently carry no internal states - the three
  states live on the horizon layer. The route needs bulk grains WITH internal states obeying a local constraint: a new ingredient.
Reading: the 0.209 deg lead points to a concrete architecture - "light and charge from a constrained discrete medium" - with a real-world
model (spin ice) showing it works. If adopted, the gyre predicts quantized charge (known), magnetic monopoles (heavy, grain scale;
consistent with none seen) and a periodic theta, which turns 0.209 deg into a consequence of n = 1. Not yet built; the random-lattice and
Lorentz questions decide whether it can be.

### Feasibility survey (literature, 2026-12-09 23:15, no claim): emergent compact U(1) on random events?
- Exists: gauge fields formulated directly on causal sets - SU(n) Yang-Mills and charged scalars written with holonomies, volumes and
  causal relations only (Sverdlov, arXiv:0807.2066, 0807.4709). So electromagnetism on the gyre's random events can at least be written.
- Exists: emergent light is robust to disorder - in spin ice with random couplings, gauge invariance lets disorder couple only to E and
  gradients of A, so the photon stays gapless (Savary & Balents, arXiv:1604.04630).
- Exists: classical Maxwell on unstructured random meshes is routine (discrete exterior calculus / unstructured FDTD), isotropic on average.
- Missing: an ice-rule (Gauss-law) constrained discrete medium on random spacetime events giving emergent COMPACT U(1) light that is
  Lorentz invariant. Lattice spin ice violates Lorentz symmetry (Pace, Castelnovo, Laumann 2021). Nobody has built the gyre's route.
- Caveat to check: spin-model (Ising-like) routes to a Coulomb phase usually need a bipartite structure to orient the emergent field;
  a direct U(1) link variable on an arbitrary graph does not. Random point sets are generally not bipartite.
Verdict: not ruled out, not built. The gyre's lead is an open research question with all its parts separately in the literature.
Next concrete step: a classical toy - compact U(1) link angles (or an ice rule) on a 3D random Delaunay graph - checking (i) two transverse
light modes with one speed on average, (ii) quantized defect charges, (iii) direction-averaged isotropy versus graph size.


## v235 (pre-registered, code/randlight_predeclared.md + randlight_amendment.md, SHAs on file): light and quantized monopoles on RANDOM points - PASS
Amendment before judging: the first run put random points on the cube walls; 3956 of 21707 tetrahedra came out flat, the mesh had holes
(monopole total -8, errors to 19%). Not scored. Replaced by a periodic box; criteria translated to the same intent.
- G1 PASS: pure gradients (gauge modes) cost zero energy to 9e-18.
- G2 PASS: lowest modes cluster 12 / 24 / 16 - exactly two polarisations per direction, as in empty space; cluster-mean speed within 0.3% of exact.
- G3 PASS: worst error of the 36 lowest modes 1.05% (2000 points) -> 0.33% (8000 points), shrinking like grain-spacing squared.
- G4 PASS: random link ANGLES give a whole-number monopole in each tetrahedron (to 4e-16), total exactly 0 on the closed mesh.
Meaning: the compact-U(1) ingredient (angles on links of a random grain graph) works on random points: light emerges with one speed and
two polarisations and magnetic charge is automatically quantized. Not yet tested: random SPACETIME events (Lorentz), discrete link states
with an ice rule (electric charge as defects), quantum light. Code: code/randlight.py; results code/randlight_2000.json, randlight_8000.json.


## v236 (pre-registered, code/icerule_predeclared.md, SHA on file): an ice rule on random points - PASS
Three-state links (-1, 0, +1) on a periodic Delaunay graph of 8000 random points; every flow pattern with zero net flow into each
grain counted equally; sampled with a worm Monte Carlo in C (code/icerule_graph.py, icerule_worm.c, icerule_analyse.py; icerule.json).
- I1 PASS: 49.7% of grains have an odd number of links, so a two-state (+-1) ice rule is impossible there - half the grains would be
  forced to carry charge. A random grain graph needs a zero link state: three states, the same count as the H ledger.
- I2 PASS: Coulomb phase. The coarse-grained flow is divergence-free (longitudinal/transverse 1.6e-5) and its transverse spectrum
  is flat (ratio 1.00), i.e. an entropic Maxwell stiffness - the classical precondition for emergent light in quantum spin ice.
- I3 PASS: a rule violation pair (+1, -1) is free (weight at large separation 0.99 of short) and its log-weight follows the
  periodic Coulomb Green function (R^2 0.95) far better than a confining exponential (R^2 0.72).
Meaning: on random grains, charges can be defects of a local Gauss-law rule, with Coulomb's law emerging. Together with v235 the
compact-U(1) ingredient behind 0.209 deg now has a working random-grain realisation - classically. Still open: quantum dynamics
(ring exchange; photon speed and the value of the coupling), random spacetime events (Lorentz), and the coupling's size (alpha).


## v237 (pre-registered, code/ringex_predeclared.md, SHA on file): quantum ring exchange on random grains - PASS (harmonic level)
The grain graph knows no geometry, so its quantum dynamics is ring exchange with ONE strength on every triangle loop. In the Coulomb
phase (v236) the light it carries comes from the unweighted curl-curl operator. Periodic random graphs, 2000 and 6000 points:
- Q1 PASS: gradients cost nothing exactly; only the 3 uniform-field zero modes; every mode transverse.
- Q2 PASS: the spectrum's biggest gaps sit exactly after 12, 36 and 52 modes - the 12/24/16 shells of light on a torus. Frequency
  ratios 1.406 and 1.709 against sqrt2 = 1.414 and sqrt3 = 1.732: linear and massless. No disorder-trapped modes below the light.
- Q3 PASS: directional spread of the lowest shell 2.5% -> 1.6% as the graph grows.
- Speed is set by the graph alone: c = 0.557 x sqrt(U K) per mean grain spacing, the same at both sizes.
Meaning: uniform local rules on random grains are enough for one light speed in every direction - geometry is not needed as an input.
With v235-v236 the chain random grains -> three-state links -> ice rule -> Coulomb charges -> light is now realised in toy form.
Open: U/K (which sets alpha), quantum effects beyond harmonic order, and the step to random spacetime events (Lorentz).
