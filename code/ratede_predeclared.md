# v310 pre-registration: EX1 fix (a) - dark-energy tension tracks the RATE of particle-making and relaxes
Filed 11 Dec 2026 (14:36 CST) before any fit. User option 1 after v309 (cumulative version excluded, delta chi2 +54).

## Model (code/ratede.py; data, likelihood, fitter as v283/v309)
Tension is built at the particle-making rate psi(t) (Madau-Dickinson star-formation rate; black-hole accretion has the same shape)
and relaxes with time constant tau: drho/dt = (psi - rho)/tau, i.e. rho(t) = Int psi(t') e^{-(t - t')/tau} dt' / tau.
G_tau(z) = rho(t(z)) / rho(t0); t(z) from a fiducial background (Omega_m 0.31, h 0.677) - shape only.
tau -> infinity recovers v309's cumulative model; tau -> 0 gives dark energy proportional to the star-formation rate itself
(~10x today's at z ~ 2).
- R1: rho_DE = Ode G_tau(z); one new parameter tau in [0.05, 100] Gyr (log-scanned, then refined).
- R2: rho_DE = Ode [f0 + (1 - f0) G_tau(z)]; two new parameters.
## Criteria
- Q1: R1's best fit must be no worse than LambdaCDM (delta chi2 <= 0). Kill line: delta chi2 >= +9 for every tau excludes "all dark
  energy from relaxing particle-making". Expectation: FAIL (short tau gives far too much dark energy near z ~ 2; long tau -> v309).
- Q2: R2 must beat LambdaCDM by delta chi2 <= -4 with a rate share (1 - f0) >= 0.1, and is compared with the adopted QCD model
  (delta chi2 -7.89, two parameters). Expectation: FAIL or weak (any preferred share small).
- Reported: R1's chi2 profile in tau; R2's best (f0, tau); the rate share allowed at 2 sigma.
## Recorded limits
Star-formation-rate shape uncertain by ~20-30%; time-redshift relation fixed for the kernel; background only (no perturbations).
