# v320 pre-registration: HB1 - can the three-state ledger carry FERMI STATISTICS (anticommuting fermions)?
Filed 11 Dec 2026 (16:28 CST) before computing. User option 2 after v319.

## Literature (known before filing)
- Fradkin-Kadanoff: a chain of N-state cells has native "parafermion" excitations that exchange with phase e^{2 pi i/N}; for N = 2
  these are Majorana fermions (phase -1), for N = 3 Z3 parafermions (phase e^{2 pi i/3}).
- Bravyi-Kitaev "superfast" (BKSF) encoding: fermions on a graph's vertices are carried locally by two-state cells on its EDGES;
  a honeycomb has 3/2 edges per vertex, so 1.5 two-state cells per fermion mode (also Derby-Klassen's compact encoding). Kitaev's
  honeycomb model: Majorana fermions from two-state cells on a honeycomb.
## Tests (code/hbfermi.py, exact small systems)
- C1 (native statistics of three-state cells): build Fradkin-Kadanoff operators on a 3-cell qutrit chain; measure the exchange phase
  chi_1 chi_2 = phase x chi_2 chi_1. Expectation: phase = e^{2 pi i/3} (parafermions), NOT -1: the ledger's native excitations are
  not fermions.
- C2 (fermions by encoding, qubits): BKSF operators on one hexagon (6 vertices, 6 edges) and two hexagons (10 vertices, 11 edges):
  every required relation (edge operators sharing a vertex anticommute, disjoint ones commute, vertex parities anticommute with their
  edges) holds to < 1e-12. Expectation: PASS.
- C3 (the same encoding on three-state cells): embed each edge's two-state cell in a qutrit (X swaps states 0 and 1, Z = diag(1, -1, 1)).
  Measure the relation failures on the FULL qutrit space and on the subspace with state 2 frozen out. Expectation: fails on the full
  space (state 2 commutes where it should anticommute), holds exactly with state 2 frozen.
- Verdict: Fermi statistics on the ledger are POSSIBLE but NOT NATIVE if C1 gives Z3 and C3 needs the frozen state: cost = 1.5 cells
  per fermion mode and one of three states frozen per cell (using ln 2 / ln 3 = 63% of each cell's capacity). Graded PASS (possible)
  with that cost recorded; FAIL if no encoding works even with the frozen state.
## Recorded limits
Small exact systems; only BKSF tried (others exist); the frozen third state is assumed enforceable (e.g. by an energy penalty) - not
derived; gauge/loop constraints of BKSF noted, not imposed.
