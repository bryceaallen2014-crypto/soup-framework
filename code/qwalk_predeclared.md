# v143 pre-registration: 2D layer as a local reversible gate network (quantum walk) in a bowl
Gate rule (qwalk2.py): U = P . Sy' . C . Sx . C ; C = coin rotation theta; Sx shifts s=0 +x / s=1 -x; Sy' = H Sy H (y-shift in the
rotated coin basis -> isotropic 2D Dirac continuum; plain split-step was 2x anisotropic, found in theory step, disclosed);
P = exp(-i V), V = 0.5 m_eff wb^2 r^2 per step. Periodic 80x80 grid. Quasi-energies from U psi = exp(-iE) psi.
Theory (free dispersion, computed before): rest quasi-energy 2 theta; isotropic to 1e-6; m_eff = 0.3112 (theta 0.15), 0.5475 (theta 0.25).
Quantum (Bohr-correct) predictions with hbar = 1 in step units, wb = 0.02, for each theta in {0.15, 0.25}:
Q1: lowest upper-band levels: (first excited cluster - ground) = wb and (second excited - ground) = 2 wb, each within 5%.
Q2: degeneracies of ground, 1st, 2nd excited clusters = 1, 2, 3 (cluster tolerance 0.1 wb).
Q3: ground state <r^2> = 1/(m_eff wb) (= 160.7, 91.3) within 10%.
Q4: zero-point shift E_ground - 2 theta = wb within 10%.
PASS = Q1-Q4 at both theta. Recorded either way.
Framing (stated in advance): quantum walks are known to reproduce Dirac/Schroedinger physics; this checks that a code-like 2D layer
carries the right quantization with hbar/m fixed by its gate rule, which the classical knot models (v131-v142) could not.
