# HB1: every bulk field read out from the 2D ledger (user idea, 11 Dec 2026 00:51)
User: "is there any chance the Higgs field is directly tied to the 2D information layer - this would go for all fields. Bits on the 2D
boundary of the sphere pointing inwards would behave like fields and waves in 3D."

## The idea in Gyre terms
The ledger (honeycomb of three-state cells on horizons, C22) stores; the bulk runs. HB1 says more: every bulk field - Higgs, light,
fermions - is the inward projection of ledger data, the way a field inside a closed surface is fixed by its surface values
(Dirichlet / Huygens-Kirchhoff) and the way holography rebuilds bulk fields from boundary data (HKLL: deep points use wide patches).

## Kill tests, in order
1. Lattice leak (v306): a field rebuilt from a honeycomb of inward sources must not carry the honeycomb's directions into wave speeds
   beyond Lorentz-violation limits. (This is what v193 found for the old boundary-pixel model.)
2. Three-state amplitudes: a cell holds one trit, not a real number; a smooth field needs many cells per value. Noise from that
   coarse-graining must stay below the swerve and noise bounds (v299, v301).
3. Spin: vectors (light) and spinors (fermions) from the same projection - needs boundary data with direction and handedness.
4. Dynamics: the projection stores fields but does not set their laws (the Higgs potential, masses, couplings). Unless ledger counting
   gives a small number unaided (Higgs vev / Planck ~ 1e-17), HB1 is a re-description, not a derivation (same wall as v303).
5. Our universe is not anti-de Sitter: the ledger is spread over every horizon (observers' and black holes'), and de Sitter
   holography is unsolved. Any result here is toy-level.

## v306 (pre-registered, code/hbleak_predeclared.md, SHA on file; code/hbleak.py, hbleak.json): kill test 1, lattice leak - PASS
Scalar wave rebuilt inside a unit sphere from a honeycomb of inward sources (discrete Kirchhoff-Helmholtz, 1,280 - 81,920 cells).
- K0 PASS: at 81,920 cells the rebuilt wave matches the exact one to 2.3e-4.
- K1 PASS: direction-dependence of the wave speed A falls as (ka)^1.99 (A 2.2e-3 at ka 0.99 -> 3.5e-5 at ka 0.12): no first-order leak.
  The mean speed shift is ~1e-9 (none).
- K2 PASS: the coefficient c2 = A/(ka)^2 stays 6e-4 - 2.3e-3 for kR 5, 10, 20 (no growth with size).
- K3 PASS: with cells at the ledger spacing (2.096 l_P) the leak scale is E_A = 1.2e20 GeV - above the Planck energy, 1e9 x beyond the
  Fermi GRB 090510 bound (1.3e11 GeV).
Reading: the old boundary-pixel model's problem (v193) came from rebuilding each bulk point from NEARBY boundary points. Rebuilt from
the whole surface (the holographic way), the honeycomb's directions cancel to second order and are invisible. HB1 survives kill test 1.
Honest weight: this is mostly a check that the projection is a good quadrature - expected to pass. The hard tests are 2 (one trit per
cell, not a real number) and 4 (what sets the laws and the Higgs's size).

## v307 (pre-registered, code/hbtrit_predeclared.md, SHA on file; code/hbtrit.py, hbtrit.json): kill test 2, one trit per cell - PARTIAL
Real field rebuilt from one stochastic trit per sublattice cell (A: the field, B: its inward slope), 2,560 - 163,840 trits.
- T0 PASS: noise sigma = 0.219 (ka)^1.03 (0.155 at ka 0.70 -> 0.018 at ka 0.088), as estimated (~0.2 ka). Rounding error alone ~1e-4.
- T1 FAIL (worst case, narrowly): read as a speed offset kept coherent along a photon's whole path, the noise scale is 2.5e19 GeV vs the
  3.4e19 GeV needed (2.8 Planck energies; stochastic-foam bound, GRB 090510): misses by 1.35x.
- T2 PASS (realistic): the noise changes from wavelength to wavelength, so over GRB 090510's path it averages to 1.5e-40 for a 30 GeV
  photon (effective scale 2e41 GeV).
- Capacity (reported): ~2e122 trits on the Hubble horizon fill every bulk mode only up to ~0.2 GeV; higher-energy physics uses a sparse
  fraction of modes (the Cohen-Kaplan-Nelson-type holographic limit; consistent, not a kill).
Reading: the trit ledger is noisy at the level of one part in (E / 5.8e18 GeV) per wavelength - invisible unless that noise is coherent
along whole paths, where it sits at the edge of the best bound. A smarter trit code (error diffusion, as in image dithering) should cut
it; untested.

## v308 (pre-registered, code/hbdither_predeclared.md, SHA on file; code/hbdither.py, hbdither.json): dithered trit code - FAIL as worded
Ternary error diffusion (sigma-delta) along a serpentine path over the cells, instead of random rounding.
- D0 PASS: noise far lower at every grid: sigma = 0.060 (ka)^1.97 (0.029 at ka 0.70 -> 4.8e-4 at ka 0.088; 38x below v307 at the finest
  grid). The noise became SECOND order: the dithering pushes it to short wavelengths and the smooth rebuild filters it.
- D1 FAIL as worded: E_N = 5.83e18 / c^(1/p) = 2.4e19 GeV < 3.4e19. Wording flaw: with p ~ 2 this is a QUADRATIC scale (noise
  (E/E_N)^2), and comparing it with a LINEAR foam bound is meaningless - the criterion was written assuming p = 1.
- D2 PASS: worst-case speed noise at 30 GeV is 5.8e-36, 17 orders below the foam line (8.8e-19). (v307's fit also sat below the line at
  30 GeV, 2.9e-19: its E_N wording assumed exact linearity.)
Reading: graded FAIL as worded (the bar was misdesigned, as recorded). Physically, a dithered trit ledger stores a field with noise
~0.06 (E / 5.8e18 GeV)^2 per wavelength - invisible even in the worst case. The dithered code is a choice the ledger would have to
make, not derived from the three-state rule.

## DECISION (user, 11 Dec 2026 01:03): kill test 2 accepted as CLEARED, with the condition that the ledger stores fields with a
dithered (error-diffusion) trit code - a choice, not derived. HB1 PAUSED after v308; open: kill test 3 (light, fermions), 4 (Higgs size).

## v316 (pre-registered, code/hblight_predeclared.md, SHA on file; code/hblight.py, hblight.json): kill test 3a, light - PASS
A light wave (transverse vector, two polarisations, six directions) rebuilt from TANGENTIAL surface data only (Franz / Stratton-Chu
form; each cell holds 4 numbers: two tangential E, two tangential H). Sign convention fixed by the K0 check: (-1, -1).
- L0 PASS: at 81,920 cells the rebuilt wave matches the exact one to 1.4e-4 (2.3e-3 at 5,120 cells; falls as (cell size)^2).
- L1 PASS: no spurious longitudinal part: |khat . E| <= 1.1e-4 at the finest grid, falling ~4x per halving of cell size. Light comes
  out transverse with both polarisations.
- L2 PASS: with dithered trits (4 per cell; cell twice as wide), noise = 0.155 (ka)^1.92 (all four grids; 0.153, 1.92 on the three
  finest); worst-case speed noise at 30 GeV 3e-34, 15 orders under the foam line.
- Reported: a light-carrying ledger cell needs 4 trits = 16 ln 3 Planck areas.
Reading: the ledger can store light as well as scalar fields - transverse, both polarisations, no leak, quiet with a dithered code.
Kill test 3 still needs its second half: fermions (spinors with handedness, 3b).

## v317 (pre-registered, code/hbfermion_predeclared.md, SHA on file; code/hbfermion.py, hbfermion.json): kill test 3b, fermions - FAIL as worded (F2), physically clean
A left-handed Weyl spinor wave (6 directions) rebuilt from surface data. Weyl kernel convention c = -i (fixed by F0).
- F0 PASS: Weyl-kernel readout (4 numbers per cell) matches the exact wave to 2.0e-4 at 81,920 cells (falls as (cell size)^2).
- F1 PASS: right-handed admixture <= 9.7e-5 (only quadrature error in other directions; the kernel itself is left-handed).
- F2 FAIL as worded: componentwise readout has right-handed admixture ~1e-14 - zero to rounding at every grid - so it cannot "fall
  with cell size". Wording flaw: for a plane wave the projector commutes with a scalar readout, so purity is exact by linearity.
- F3 PASS: dithered trits, noise 0.181 (ka)^2.08; worst case at 30 GeV 7e-37, under the foam line by 18 orders.
- Reported: the same left-handed surface data read with the RIGHT-handed kernel give garbage (error 3.6, i.e. no wave): the
  handedness lives in the readout rule (the kernel), not in the stored trits.
Reading: the ledger can store fermion waves as well as scalars and light; handedness is a property of the readout, so chirality stays
an input (as v224 found from the bulk side). Not tested: Fermi statistics (trits are not anticommuting numbers).

## v319 (pre-registered, code/hbhiggs_predeclared.md, SHA on file; code/hbhiggs.py, hbhiggs.json): kill test 4, Higgs size - FAIL
The ledger's only large number is the count of cells on our horizon (9.0e122 Planck areas; 2.0e122 trits). Tried v / M = N^(-p) for
all simple fractions p = m/n (n <= 16), two Planck conventions, two counts: 316 tries.
- H1 FAIL: no try within 5%. Nearest: p = 2/15, off by 2.0-2.5x. (Even a hit would carry a 6.5% chance per target of being luck.)
- H2 FAIL for every p: any such rule ties the Higgs value to the horizon, which grows with time; since nucleosynthesis the Higgs value
  would have changed by at least 300x (p = 1/16), against a BBN limit of ~10%.
Reading: ledger counting cannot set the Higgs's size; and ANY rule tying a particle-physics constant to the horizon count would make
it drift over cosmic time, which nucleosynthesis forbids. The Higgs value stays an input (as alpha, G and dark energy's value).
HB1 summary: the ledger can STORE every field type (scalars v306-v308, light v316, fermion waves v317) quietly, with no lattice leak;
it does not SET their properties (handedness lives in the readout, v317; sizes are inputs, v319). Fermi statistics untested.

## v320 (pre-registered, code/hbfermi_predeclared.md, SHA on file; code/hbfermi.py, hbfermi.json): Fermi statistics - PASS (possible, not native)
- C1: the three-state cells' NATIVE excitations (Fradkin-Kadanoff) exchange with phase e^{-2 pi i/3} - Z3 parafermions, not fermions
  (fermions need phase -1).
- C2 PASS: the Bravyi-Kitaev "superfast" encoding carries fermions locally on a honeycomb's edges; every anticommutation relation holds
  exactly on one and two hexagons (1.5 cells per fermion mode).
- C3: on three-state cells the same encoding FAILS (relation error 2, from state 2) unless state 2 is frozen out; with it frozen it is
  exact. Cost: each cell then uses ln 2 / ln 3 = 63% of its capacity.
Reading: the ledger CAN carry real fermions (anticommuting, Pauli exclusion), but only by freezing one of its three states and using
1.5 cells per fermion mode. Left alone, a three-state ledger's natural particles are Z3 parafermions - anyons with a 120-degree
exchange phase, not fermions. Fermions are therefore an encoding choice, like handedness (v317).

## v321 (pre-registered, code/parafermion_predeclared.md, SHA on file; code/parafermion.py, parafermion.json): parafermionic horizons - UNOBSERVABLE
If horizon cells form a Z3 topological phase (v320's native parafermions):
- O1: the entropy shift (topological term ln 3) is 1e-79 of a 10-solar-mass black hole's entropy; 4e-41 even for a 1e12 kg black hole
  evaporating today. Unobservable.
- O2: the area step 4 ln 3 l_P^2 counts states per cell, not exchange statistics: prediction 6 unchanged.
- O3: any effect on Hawking radiation is a microstate correlation suppressed by e^{-S} (10^(-1e40) or smaller). Unobservable.
- O4: statistics matter at order one only for black holes of ~2e-8 kg (entropy ~10) - none observed.
Reading: the parafermion lead is closed: whatever statistics the horizon cells have, only their COUNT (4 ln 3 area steps) can show.
HB1 COMPLETE (v306-v321): the ledger stores every field type quietly; it sets none of their properties.

## CLOSED (user, 11 Dec 2026 16:30)
Consistent reading recorded in CORE_MODEL: the ledger stores every field type; it sets none of their properties.
