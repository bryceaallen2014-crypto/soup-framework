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
