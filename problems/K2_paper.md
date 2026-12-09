# K2 paper stage: who emits the light when an electron drops a rung? (2026-12-08)

Paper kill test (METHOD.md steps 1b-2). Not a pre-registered test; numbers are standard hydrogen values.

## Constraints
- Spectral lines are sharp: emitted frequency = (E_upper - E_lower)/hbar.
- Stationary states (ground state) do not radiate.
- Hydrogen 2p -> 1s rate 6.27e8 per second (lifetime 1.60 ns), the same for m = -1, 0, +1.
- Only some jumps are allowed (dipole selection rules).

## Candidate 1: the knot itself radiates, as a charge moving along its pilot-wave path
In a stationary state the knot follows the wave's current (v145 Born-rule picture, de Broglie-Bohm guidance).
- 1s and 2p(m=0) wavefunctions are real -> knot at rest -> no radiation ever. 2p(m=0) would never decay. FAIL.
- 2p(m=+1): knot circles the axis with v = hbar/(m_e rho). Larmor emission per photon energy, sampled over |psi|^2:
  median rate 6.2e6/s (100x too slow), mean 1.4e11/s (diverges near the axis); the rate depends on where the knot
  happens to sit (3% of positions give >10x the real rate), so identical atoms would have wildly different lifetimes.
  Emission frequency = the knot's orbital frequency (~6x below the line and smeared over positions), not the line. FAIL.
- Same mechanism as the v141 failure (self-consistent sea + knot: every knot radiates and spirals in).

## Candidate 2: the wave (the 2D code layer) radiates; the knot only rides along
The charge that sources light is the wave's charge density. In a stationary state it is static -> no radiation
(ground state stable, no classical collapse). In a superposition of two levels the density beats at exactly
(E_upper - E_lower)/hbar (guaranteed by linearity, v146) -> sharp lines at the right frequency. Allowed jumps are those
with a nonzero dipole overlap (selection rules). Dipole rate for hydrogen 2p -> 1s: 6.268e8/s (measured 6.27e8), the same
for all three m. PASS on paper. This re-derives standard quantum electrodynamics; it is consistency, not new evidence.

## Result and framework rule
Light is emitted by the wave layer, not by the knot's path. The knot is a passenger that relocates when the wave changes.
This also diagnoses v141: wrong mechanism (point-charge source), not a missing ingredient.

## Still open for K2
- Why one jump releases exactly one ripple of energy hbar*omega (needs the light field itself to be quantized: R1).
- How the knot moves during the jump (pilot-wave theory: smoothly, guided by the changing wave).
