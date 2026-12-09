# The 2D layer's rules (draft 1, 2026-12-09) — needed to derive the bit coupling (R4)

Status labels as in CORE_MODEL.md. Choices marked DECIDE need the user before any derivation.

## What is already established
- The layer lives on horizons (principle 2); one bit per (2 l_P)^2, i.e. 1 nat of Bekenstein-Hawking entropy per bit.
- Each site holds a two-component quantum state (the v143 "coin"): a qubit, i.e. an arrow on the Bloch sphere. This
  gives the layer's particles spin 1/2 (v143) and the quantum rules (v145, v146).
- Grains jam into randomly oriented hexagonal patches (phi_J = 0.867).
- Local horizon temperature at the grain scale: T = E_grain / 2 pi, with E_grain = hbar c / a.

## Rules to decide
1. **Qubits per grain (spin size).** DECIDE: one qubit per grain (spin 1/2), or a fixed small number (e.g. two -> spin 1).
   It matters because stiffness grows roughly as spin squared.
2. **Lattice.** DECIDE: hexagonal patches from the packing (each grain touches about 6 neighbours, triangular-lattice
   connectivity), or honeycomb (3 neighbours).
3. **Neighbour interaction.** PROPOSED: each tick, every pair of neighbouring qubits is acted on by the same isotropic
   two-qubit gate, exp(-i theta (sigma . sigma)/4) (it treats all directions alike, so the arrow symmetry is kept).
   Its effective exchange is J = theta x E_grain for small theta; the largest isotropic effect is the SWAP (theta = pi/2).
   DECIDE: what fixes theta (candidate: the same coin angle that fixes the layer particle's mass in v143).
4. **Tick.** PROPOSED: one tick = light crossing one grain (a / c).
5. **Temperature.** PROPOSED: the grain-scale local-horizon temperature above.

## Derivation plan (after the decisions, registered before computing)
J from rule 3 -> stiffness rho_s from known quantum-magnet results for the chosen lattice and spin (or a direct
simulation) -> correlation length xi = a exp(2 pi rho_s / T) x prefactor -> compare with 6.5e18-1.2e22.

## Disclosure (glimpse while drafting)
A rough estimate with the SWAP-strength gate, square-lattice numbers and spin 1 gives rho_s/T ~ 7.9, near the needed
8.3-9.5; spin 1/2 gives ~1.7. Because the answer is exponentially sensitive to such order-one choices, the rules above
must be decided for reasons other than this estimate, and the derivation registered before it is done.
