# v193: D1, from the 2D layer to 3+1D particles (pre-registered, code/d1_predeclared.md): PARTIAL -> F3 adopted, F1 kept as a route
F1 PARTIAL: the AdS4/CFT3 dictionary does exactly this count. A 2+1D boundary (the layer plus time) pairs with a 3+1D bulk; a bulk
   four-component Dirac field's boundary limit splits into a two-component source and a two-component response (standard in holographic
   fermion work, e.g. Iqbal-Liu, Liu-McGreevy-Vegh 2009). But this is anti-de Sitter. For de Sitter (our accelerating universe)
   no working fermion dictionary exists (dS/CFT, Strominger 2001, is incomplete and puts the boundary at future infinity, not on the
   horizon where the soup puts its layer).
F2 FAIL: domain-wall fermions (Jackiw-Rebbi, Kaplan 1992) need a bulk fermion first; a wall mode cannot create the bulk field. Wrong direction.
LV CONDITION (fails if the map is direct): graphene-type Dirac cones have a trigonal-warping term ~ (q a) sin 3 theta, i.e. a
   direction-dependent first-order correction. Unsuppressed at a = 2 Planck lengths it gives eta ~ 0.1-1; Crab-nebula bounds on electrons
   are ~1e-5 (two-sided, Maccione et al. 2007) and -8e-7 on one side (Jacobson-Liberati-Mattingly). Any layer-to-bulk map must remove
   first-order lattice terms by >= 1e4-1e6.
Decision (Claude, delegated): F3 for now. The layer supplies counting (bits, hologram rule, C15) and the horizon physics; particles and
   their quantum rules are ordinary 3+1D physics inside the bubble (principle 1). Earlier layer claims v143 (Dirac), v145 (Born),
   v146 (linearity) are re-read as "consistent with a layer origin, not derived from it". F1 stays open: it becomes live if a de Sitter
   (static-patch) holographic dictionary is found, and it must then pass the LV condition.
Failable prediction kept: no first-order (E/E_Planck) Lorentz violation for electrons or photons from the grains.

## v223 (pre-registered, code/leak_predeclared.md, SHA 797cb42f...): does soup H's honeycomb layer leak into the bulk? - PASS (under F3)
After the user adopted branch H (2026-12-09 21:08). Disclosure: Rovelli-Speziale was found while scoping, before the pre-registration.
- G1 PASS: in CORE_MODEL V3 bulk fields (Skyrme field, leptons, photons) live on the random-event bulk; no dispersion relation contains
  layer quantities, so the honeycomb's trigonal warping never reaches particles. Cost: the honeycomb Dirac route (v189 S2) is unavailable
  while F3 holds; spin 1/2 is Finkelstein-Rubinstein (S1).
- G2 PASS: discrete area spectra are boost-compatible - a boosted observer sees the same spectrum and the same minimal area (Rovelli &
  Speziale 2002, arXiv:gr-qc/0205108). Dissent: Amelino-Camelia (2002, arXiv:gr-qc/0205125) argues area and velocity operators may not
  both allow it. On a horizon the area is a gauge-invariant (isolated-horizon) quantity, the case where the argument is cleanest.
- G3 PASS: the Bekenstein-Mukhanov spectrum depends only on the number of cells, not their in-plane orientation. Numbers for a 10 M_sun
  hole: 4.2e79 Planck areas, 9.5e78 cells of 4 ln 3; random-orientation residual 3e-40. A single coherent patch (with Euler's >= 12
  defects) would have O(1) orientation order, but under F3 it couples to nothing in the bulk.
- G4 standing condition: reopening F1 (particles made from layer modes) brings back the 1e4-1e6 suppression requirement (Crab bounds).
Reading: H's biggest owed check is discharged at the level of structure. H is Lorentz-safe exactly because the layer only counts.
The price is explicit: the layer cannot be where particles come from unless a de Sitter fermion dictionary AND a warping cure appear.
