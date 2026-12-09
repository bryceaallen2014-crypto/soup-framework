# Bell test with linked knots steered by the 2D layer — pre-declared (2026-12-08)
Key point: for two knots on lines, the 2D layer can be their joint configuration space (x1, x2). A linked (entangled) pair is a
wave on that 2D layer that does not split into (wave of knot 1) x (wave of knot 2). Each knot is steered by the joint wave
(v_i = d/dx_i of its phase), so knot 1's path can depend on what happens at knot 2: the nonlocality Bell requires.
Setup: Schrodinger evolution on the 2D layer (512 x 512 grid, x in [-80, 80], hbar = m = 1, split-step). Each knot meets a
50/50 splitter at its origin (narrow Gaussian barrier, strength calibrated beforehand to 50% transmission at k0 = 5; the
calibration is setup, not outcome). Linked start: (L1 L2 + e^{i(a+b)} R1 R2)/sqrt2, where L_i = packet at -30 moving right,
R_i = packet at +30 moving left (width 4); a and b are the two analyzers' local phase settings (a on knot 1's right path,
b on knot 2's). After the packets scatter (t = 14), each knot's outcome = sign of its position.
Settings a in {0, pi/2}, b in {pi/4, -pi/4}. 3000 knot pairs started from |psi|^2 (quantum equilibrium, v124), steered by the
joint wave (bilinear-interpolated velocity, RK2, dt = 0.01). E(a,b) = <s1 s2>. CHSH S = max over the four sign patterns.
B1 Linked knots: |S| >= 2.5 from trajectories (quantum ideal 2.83; local limit 2).
B2 Control, knots steered only by their own separate waves (product start (L1 + e^{ia}R1)(L2 + e^{ib}R2)/2): |S| <= 2.1.
B3 Nonlocality shown directly: with the same starting positions, changing only b flips knot 1's outcome in >= 5% of pairs.
Also reported: E from trajectories vs E from the final |psi|^2 (should agree: equivariance).
Expected: all PASS. This shows the 2D-layer steering reproduces Bell correlations; it does not show how the soup's 2D layer
comes to encode a joint configuration-space wave for many knots (the open structural question).

Pre-result code fixes (disclosed, made after seeing 2 of 8 numbers, which failed the built-in equivariance cross-check:
trajectory E = +0.99 vs grid E = -0.67): (1) velocities now use spectral (FFT) derivatives; centred differences
under-resolve k0 = 5 on this grid (k dx = 1.56). (2) Splitter recalibrated on the same grid spacing as the 2D run.
Criteria B1-B3 unchanged.
Second pre-result fix (disclosed; seen: 1 more number, trajectory E = -0.83 vs grid E = -0.67, still failing the cross-check):
interference fringes were only ~2 grid points wide. Box halved (x in [-40, 40], dx = 0.156), k0 = 4, packet width 3, starts at
+-18, run to t = 9, splitter recalibrated at k0 = 4 on the matching grid. Criteria B1-B3 unchanged.
