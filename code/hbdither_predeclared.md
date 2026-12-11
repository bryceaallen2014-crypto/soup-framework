# v308 pre-registration: HB1 kill test 2 retried - an error-diffusion trit code (dithering) instead of random rounding
Filed 11 Dec 2026 (01:08 CST) before computing. User option 1 after v307 (PARTIAL: worst case 1.35x short of the foam bound).

## Method (code/hbdither.py; same sphere, cells, field, interior points and kR = 10 as v307)
Cells are visited along a serpentine path (face by face; within a face, rows alternate direction), separately for the two sublattice
channels (field, inward slope / k). Ternary sigma-delta: carry e; at each cell q = nearest of {-1, 0, +1} to (v + e); e = v + e - q.
The rounding error is pushed to the next cell, so the noise is high-pass along the path and the smooth Kirchhoff kernel filters it.
Deterministic code (no random draws); noise sigma = rms |phi_trit - phi_exact| at the 50 points; fit sigma = c (ka)^p over f = 8 - 64.
## Criteria
- D0: the dithered code beats v307's random rounding at every grid (sigma smaller). Expectation: PASS.
- D1 (as v307's T1 was worded): E_N = 5.83e18 GeV / c^(1/p) > 3.4e19 GeV. Expectation: PASS (p near 2 expected).
- D2 (energy-specific, the bound's own energies): worst-case speed noise at 30 GeV, c (30 / 5.83e18)^p, must be below the linear foam
  line 30 / 3.4e19 = 8.8e-19. Reported for v307 too (its fit gives 2.9e-19 at 30 GeV: v307's E_N wording assumed exact linearity).
- Verdict: PASS if D0 and D1 pass -> kill test 2 passes cleanly; then the ledger stores fields with a dithered trit code.
## Recorded limits
Path jumps (between faces) leave unshaped error; static frozen trits; scalar field; small systems extrapolated; a dithered code is a
choice the ledger would have to make (not derived from the three-state rule).
