# The 2D layer's rules (version 1, 2026-12-09; decisions by the user; fork LH1 decided for the honeycomb, 21:08) — needed to derive the bit coupling (R4)

Status labels as in CORE_MODEL.md. Choices marked DECIDE need the user before any derivation.

## What is already established
- The layer lives on horizons (principle 2); one bit per (2 l_P)^2, i.e. 1 nat of Bekenstein-Hawking entropy per bit.
- Each site holds a two-component quantum state (the v143 "coin"): a qubit, i.e. an arrow on the Bloch sphere. This
  gives the layer's particles spin 1/2 (v143) and the quantum rules (v145, v146).
- Grains jam into randomly oriented hexagonal patches (phi_J = 0.867).
- Local horizon temperature at the grain scale: T = E_grain / 2 pi, with E_grain = hbar c / a.

## Rules to decide
1. **Grain states: three (spin 1).** DECIDED (user, 15:51). Reason: 1 nat of horizon entropy per grain is closer to ln 3 = 1.10
   than ln 2 = 0.69. FLAG: chosen after the disclosed glimpse; the layer's particles must still come out spin 1/2 (check).
   Bookkeeping fix (2026-12-09, C22; branch H of fork LH1 only): with exactly ln 3 per grain and S = A / 4 l_P^2, the grain spacing
   is a = 2 sqrt(ln 3) l_P = 2.096 l_P (not 2 l_P), and one grain flip changes a horizon by 4 ln 3 l_P^2 - the area step of v218.
   No earlier result depends on a at the 5% level.
   Earlier wording: one qubit per grain (spin 1/2), or a fixed small number (e.g. two -> spin 1).
   It matters because stiffness grows roughly as spin squared.
2. **Lattice: honeycomb.** DECIDED (user). Reason: bipartite (suits antiparallel neighbours) and graphene-like (massless
   Dirac particles, as in v143). Earlier wording: hexagonal patches from the packing (each grain touches about 6 neighbours, triangular-lattice
   connectivity), or honeycomb (3 neighbours).
3. **Neighbour interaction.** PROPOSED: each tick, every pair of neighbouring qubits is acted on by the same isotropic
   two-qubit gate, exp(-i theta (sigma . sigma)/4) (it treats all directions alike, so the arrow symmetry is kept).
   Its effective exchange is J = theta x E_grain for small theta; the full SWAP is theta = pi. [CORRECTED 2026-12-09 evening: the earlier text said pi/2.]
   DECIDED (Claude, delegated by the user): the half-swap (sqrt SWAP), which is theta = pi/2 [corrected from pi/4; J = (pi/2) E_grain; v181/v182 verdicts unchanged, see problems/generations.md], the isotropic gate that entangles
   neighbours most per tick; the full swap only permutes states and makes no magnet. J = (pi/4) E_grain at first order.
4. **Tick.** PROPOSED: one tick = light crossing one grain (a / c).
5. **Temperature.** PROPOSED: the grain-scale local-horizon temperature above.

## Derivation plan (after the decisions, registered before computing)
J from rule 3 -> stiffness rho_s from known quantum-magnet results for the chosen lattice and spin (or a direct
simulation) -> correlation length xi = a exp(2 pi rho_s / T) x prefactor -> compare with 6.5e18-1.2e22.

## Disclosure (glimpse while drafting)
A rough estimate with the SWAP-strength gate, square-lattice numbers and spin 1 gives rho_s/T ~ 7.9, near the needed
8.3-9.5; spin 1/2 gives ~1.7. Because the answer is exponentially sensitive to such order-one choices, the rules above
must be decided for reasons other than this estimate, and the derivation registered before it is done.
