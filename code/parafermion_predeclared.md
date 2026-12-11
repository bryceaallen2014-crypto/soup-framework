# v321 pre-registration: do horizons carrying Z3 parafermions (v320's native ledger excitations) leave any observable mark?
Filed 11 Dec 2026 (16:30 CST) before computing. User option 2 after v320. Paper + arithmetic (code/parafermion.py).

## Background
v320: a three-state ledger's native excitations are Z3 parafermions (exchange phase 120 degrees). Anyons exist only in 2D, and the
ledger is 2D (horizons). If horizon cells form a Z3 topological phase (e.g. Z3 toric code / parafermion order), its known signatures are:
(a) topological entanglement entropy: S = A/4 - gamma, gamma = ln D, D = total quantum dimension (D = 3 for Z3 toric code);
(b) ground-state degeneracy on surfaces with handles (a black-hole horizon is a sphere: degeneracy 1);
(c) anyonic exchange of excitations living ON the surface (not emitted into the 3D bulk).
## Checks (each graded observable / not)
- O1 entropy shift gamma = ln 3 vs a stellar black hole's entropy (~1e77 for 10 Msun): relative size; observable only if > 1e-3.
- O2 area steps (prediction 6): the step 4 ln 3 l_P^2 counts cell states, not their exchange statistics -> unchanged (check: the step
  depends only on the number of states per cell).
- O3 Hawking radiation: emitted quanta are bulk fields (photons, gravitons, neutrinos) whose statistics are set in 3D; a parafermionic
  horizon could change only microstate-level correlations (Page-curve details), suppressed by e^{-S}. Observable only if the effect on
  any emission rate exceeds 1e-3.
- O4 smallest black holes (where S ~ a few): Planck-mass objects, ~1e-8 kg - no observed population.
- Verdict: OBSERVABLE if any of O1-O4 gives an effect above its bar; otherwise the parafermion lead is closed as unobservable.
  Expectation: unobservable on every count.
## Recorded limits
Assumes the horizon cells form a Z3 topological phase (not derived); does not explore exotic primordial black holes near the Planck mass.
