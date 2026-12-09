# Strength of gravity (G) - pre-declared tests (2026-12-06)
Inputs used: H0=67.4 km/s/Mpc, Omega_L=0.685, q0=-0.53, m_e, m_p, v=246 GeV, m1=2.28 meV, alpha=1/137.036.
G_obs = 6.67430e-11 (rel. unc 2.2e-5). LLR: Gdot/G = (7.1 +- 7.6)e-14 /yr. BBN: |dG/G| < ~10% at z~1e9.

S1 Horizon-set strength. Medium tension = rho_medium * l^2 with l = causal (Hubble) length, so G ~ c^2 H^2/rho_medium.
   PASS if |Gdot/G| today < 3e-13 /yr AND |G_BBN/G_0 - 1| < 0.1.
S2 Content-count strength (Dirac/Eddington type): N = number of knots (baryons) in the horizon sets G.
   Same PASS test as S1.
S3 Exponential (dimensional-transmutation) strength: M_P = m * exp(k / alpha), k in {p/q : p,q in 1..4}, m in {m_e, m_p, v, m1},
   M_P in {Planck 1.22089e19 GeV, reduced 2.435e18 GeV}.
   PASS only if best |dln M_P| < 1e-5 (G to ~2e-5) AND look-elsewhere chance probability < 1%.
S4 Bit-density strength (Jacobson entanglement equilibrium): 1/G = 4 * (bits per unit area of the 2D sea).
   Reformulation test (no number predicted): PASS if (a) required bit spacing is computed, (b) constant G implies
   new bits are written as the horizon grows, and (c) the bit-writing rate reproduces the expansion via
   Padmanabhan dV/dt = L_P^2 (N_sur - N_bulk) for the measured LCDM-like history (|residual| < 1% today).
S5 Neutrino link (new, falsifiable): if the sea's bit spacing and the medium scale are tied by
   rho_DE = m1^4 (coefficient 1), then G * m1^4 = 3 H0^2 Omega_L c^2 (hbar c)^3 / (8 pi c^4) [kinematic inputs only].
   PASS if implied m1 is within 5% of the registered 2.28 meV.
