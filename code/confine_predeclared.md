# v290 pre-registration (paper brainstorm + kill checks): can the twist medium itself confine colour?
Filed 10 Dec 2026 (21:00 CST) before computing. User chose option 2 after asking what the strong force is in Gyre and how pulling a
quark makes new pairs (answer recorded: borrowed QCD - flux tube, string breaking; the 2D ledger lives on horizons, not under particles).
Paper stage only: NO new principle is adopted here (moratorium).

## Target
Lattice string tension sigma = (0.44 GeV)^2 = 0.19 GeV^2; flux tube carries SU(3) N-ality (baryons = three quarks at a Y).

## Candidates and kill checks (numbers fixed or sourced now; computed in code/confine.py)
- C1 compact abelian confinement (Polyakov / dual superconductor): Gyre's compact U(1) links have quantized monopoles (v235). 4D compact
  U(1) (Wilson action) confines for beta < beta_c = 1.0111 (e^2 = 1/beta) -> alpha_c = 1/(4 pi beta_c).
  K1: PASS-structural if alpha_em < alpha_c < alpha_s(1 GeV) (~0.5): same medium, light Coulomb, a strongly coupled sector confined.
  Structural kill stated now: an abelian sector has no N-ality - it cannot hold three quarks at a Y. Expectation: K1 passes the
  coupling ordering, fails on group structure.
- C2 Z3 centre vortices from three-state grains (Gyre's three states ~ Z3, omega = e^{2 pi i/3}): random vortex piercings with area
  density rho give sigma = (3/2) rho. K2: if vortex density is set by the grain scale (rho ~ 1/l_grain^2, l_grain ~ 2 l_P), compare
  with 0.19 GeV^2. FAIL if off by > 1e3. Expectation: FAIL by ~1e38 (density must come from QCD's running - borrowed).
- C3 twist-field strings (the compact twist angle winds by 2 pi around a global string): tension ~ pi f^2 ln(f/m) with ln ~ 100;
  allowed f window: f <= 7e15 GeV (v256), f >= alpha/(2 pi g_max) with g_max = 6.3e-13 /GeV (astrophysical photon-coupling limit
  quoted in arXiv 2609.25202). K3: FAIL if the minimum tension exceeds 0.19 GeV^2 by > 1e3. Expectation: FAIL by ~1e20.
- C4 colour horizon (literature: Castorina, Kharzeev & Satz 2007 - string breaking as Hawking-Unruh tunnelling through a colour
  event horizon; T = sqrt(sigma / 2 pi)). Gyre reading: "every horizon is the glass" would put a ledger on the colour horizon.
  K4: T vs the lattice QCD crossover 156.5 MeV (HotQCD). PASS (consistent, borrowed) if within 15%. Expectation: PASS (~175 MeV).
  K4b (Gyre-specific): ledger cells on a colour horizon are Planck-area (branch H) -> area quantization invisible (~1e38 cells);
  stated now: no failable Gyre prediction unless a new cell size (~1/sigma) is postulated - which the moratorium forbids here.

## Verdict rule
Twist medium confines on its own only if some candidate passes its kill check AND carries N-ality. Otherwise: confinement stays
borrowed QCD; C4 recorded as the Gyre-compatible picture of string breaking (interpretation, no prediction).
