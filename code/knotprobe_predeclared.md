# v288 pre-registration: proton radius and Y-junction string tension from the knot stiffness (thread 2)
Filed 10 Dec 2026 (20:45 CST) before computing. User chose option 1.

## Model (C16, V5): baryon = Skyrme knot of a unit 4-vector field (hedgehog), collective quantization (Adkins-Nappi-Witten 1983,
## Adkins-Nappi 1984). Stiffness = pion decay constant; Skyrme coupling e = the one knot-scale number Gyre does not fix.
Equations (ANW conventions, F_pi = 2 f_pi, x = e F_pi r, beta = m_pi/(e F_pi)):
 profile: (x^2/4 + 2 sin^2F) F'' + (x/2) F' + sin2F F'^2 - sin2F/4 - sin^2F sin2F/x^2 - (beta^2/4) x^2 sinF = 0, F(0) = pi, F(inf) = 0
 M = (4 pi F_pi/e) Int x^2 [ (F'^2 + 2 sin^2F/x^2)/8 + (sin^2F/x^2)(sin^2F/x^2 + 2F'^2)/2 + beta^2 (1 - cosF)/4 ] dx
 lambda = (2 pi/3) Lam/(e^3 F_pi), Lam = Int x^2 sin^2F [1 + 4(F'^2 + sin^2F/x^2)] dx;  M_N = M + 3/(8 lambda), M_Delta = M + 15/(8 lambda)
 <r^2>_{I=0} = -(2/pi) Int r^2 sin^2F F' dr;  <r^2>_{I=1} = Int r^4 sin^2F[...] / Int r^2 sin^2F[...] (same bracket as Lam)
 proton: r_p^2 = (<r^2>_0 + <r^2>_1)/2; neutron: r_n^2 = (<r^2>_0 - <r^2>_1)/2.

## Fitting rule (fixed now)
- Gyre's stiffness fixed at the physical value: f_pi = 92.1 MeV (F_pi = 184.2 MeV); m_pi = 138.0 MeV.
- ONE fit: e from the Delta-N splitting, M_Delta - M_N = 3/(2 lambda) = 293.1 MeV. Everything else is a prediction.
- Paper note (before computing): with F_pi = 186 MeV the classical + rotational M_N has a minimum ~1.4 GeV (massless estimate from ANW's
  36.5 F_pi/e and 50.9/(e^3 F_pi)), so M_N cannot be fitted - the known Skyrme mass excess (cured in the literature by one-loop/Casimir
  terms of order -0.5 GeV, not computed here).

## Criteria
- T0 (validation): massless pions, F_pi = 129 MeV, e = 5.45 must reproduce ANW: M_N 939, M_Delta 1232 MeV (+-1%), isoscalar radius 0.59 fm.
- P1 proton charge radius: PASS if r_p within 15% of 0.8409 fm (muonic hydrogen / CODATA 2018). Expectation: PASS (~0.8-0.9 fm).
- P2 neutron: PASS if r_n^2 < 0 and within 50% of -0.1155 fm^2. Expectation: sign right, size uncertain.
- P3 nucleon mass with the fitted e: reported; graded FAIL if > 20% above 938.9 MeV. Expectation: FAIL (~1.3-1.6 GeV, the known excess).
- P4 string tension (Gyre's Y-junction picture: quarks = crease ends inside the knot). The S^3 field has pi_1 = 0: no topological
  line defect, so a crease string is not protected. Best Gyre-native estimate, fixed now: a tube of pion (sine-Gordon) wall, wall
  tension 8 f_pi^2 m_pi (Skyrme term vanishes for a planar wall), tube radius = the knot's length unit 1/(e F_pi) from the P1 fit:
  sigma = 2 pi r sigma_wall. PASS if sigma within a factor 2 of the lattice value (0.44 GeV)^2 = 0.19 GeV^2. Expectation: FAIL low.
- Overall: Skyrme radii passing = CONSISTENT (known physics: C16 borrowed, not a Gyre derivation); Gyre-specific content is P4.

## Recorded limits
Classical hedgehog + rigid rotor; no Casimir or loop corrections; no deformation (Delta and N share a profile); P4's tube is one
estimate (unstable pion walls are known - Son & Stephanov 2008); lattice sigma is the comparison, not a derived Gyre number.
