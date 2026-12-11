# v316 pre-registration: HB1 kill test 3a - can light (a transverse vector wave) be read out from the three-state ledger?
Filed 11 Dec 2026 (16:12 CST) before computing. User option 4 (resume HB1). Fermions (kill test 3b: spinors, handedness) come next.

## Method (code/hblight.py; same sphere and honeycomb cells as v306-v308)
A light wave inside the sphere: E = e_pol exp(i k n.x), H = n x E (units c = 1), two polarisations, several directions.
Rebuild from the surface using only TANGENTIAL boundary data (Franz form of the Stratton-Chu integral):
  E(x) = s1 Sum_i w_i grad G x (nhat x E)_i + s2 (i/k) Sum_i w_i [ Hess G . (nhat x H)_i + k^2 G (nhat x H)_i ],
G = e^{ikr}/(4 pi r). Each cell must hold 4 numbers (two tangential E, two tangential H), i.e. 4 trits per cell (area per trit
a^2 = 4 pi / (4 N)). The signs s1, s2 in {+1, -1} are fixed by the K0 check (whichever pair reproduces the exact wave) - recorded
as a convention fix, not a fit.
## Criteria
- L0 (continuous data): at 81,920 cells, kR = 10, rebuilt E matches the exact wave to < 1e-3 (both polarisations, 6 directions,
  50 interior points). Expectation: PASS (same quadrature as v306).
- L1 (transverse, the key test): the rebuilt field has no spurious longitudinal part: |khat . E_rec| / |E| < 1e-3 at that grid, and
  it falls with grid size. Expectation: PASS.
- L2 (trits, dithered as v308, real fields cos/sin parts each with 4 trit channels): noise sigma = c (ka)^p with p >= 1.8, and the
  worst-case speed noise at 30 GeV, c (30/E_cell)^p with E_cell = 5.83e18 GeV / 2 (4 trits per cell doubles the cell size), below
  the stochastic-foam line 8.8e-19. Expectation: PASS.
- Reported: a light-carrying ledger cell needs 4 trits = 16 ln 3 Planck areas (vs 4 ln 3 for one trit).
## Recorded limits
Free-space vector wave (no charges); static frequency-domain; tangential data assumed stored, not derived from the three-state rule;
the polarisation information needs 4 channels per cell, a choice.
