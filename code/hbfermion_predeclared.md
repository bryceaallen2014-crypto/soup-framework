# v317 pre-registration: HB1 kill test 3b - can a fermion (a left-handed Weyl spinor wave) be read out from the ledger?
Filed 11 Dec 2026 (16:15 CST) before computing. User option 1 after v316 (light passed).

## Method (code/hbfermion.py; same sphere and honeycomb cells as v306-v316, kR = 10)
Left-handed Weyl wave: psi = u exp(i k n.x) with (sigma.n) u = -u (helicity -1/2). Two readouts:
- W (Weyl kernel): psi(x) = c Sum_i w_i S(x - y_i) (sigma.nhat_i) psi_i, S = (k + i sigma.grad_x) G, G = e^{ikr}/(4 pi r).
  Needs only psi on the surface: 2 complex = 4 real numbers per cell. The constant c in {+1, -1, +i, -i} is fixed by the F0 check
  (convention, recorded). This kernel solves the left-handed equation by construction, so handedness is put in by the choice of
  kernel.
- S (componentwise Kirchhoff, as v306): each spinor component rebuilt as a scalar from its value and normal slope (8 numbers per cell).
  Handedness is NOT built in; it must survive the discrete readout.
## Criteria
- F0: W at 81,920 cells matches the exact wave to < 1e-3 (6 directions). Expectation: PASS.
- F1: W's right-handed admixture |P+ psi_rec|, P+ = (1 + sigma.n)/2, < 1e-3 (a code check; ~0 by construction).
- F2 (the real storage test): S's right-handed admixture < 1e-3 at 81,920 cells and falling with cell size. Expectation: PASS
  (componentwise errors ~ (ka)^2 are not helicity-biased).
- F3: W with dithered trits (4 per cell): noise c (ka)^p with p >= 1.8 (all four grids), worst-case speed noise at 30 GeV below the
  foam line 8.8e-19 (cell energy 5.83e18 / 2 GeV as v316). Expectation: PASS.
- Reported: left-handed surface data read with the RIGHT-handed kernel - error size (does the ledger data itself know its
  handedness, or only the kernel?).
## Recorded limits
Classical single-particle waves: Fermi statistics (anticommuting amplitudes, Pauli exclusion) are NOT tested - trits are not Grassmann
numbers; the 2 pi sign of spinors is carried by the local frame, assumed; handedness enters through the kernel (as v224: allowed,
not derived).
