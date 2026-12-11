# v312 pre-registration: EX2 reversed - the medium pushed OUT of clumps into voids (dark energy may turn negative beyond z ~ 1)
Filed 11 Dec 2026 (14:58 CST) before any fit. User option 1 after v311.

## Model (code/pushout.py; data, likelihood, fitter as v283/v309/v310)
Shape from v311's machinery with the reversed sign (A < 0): rho_DE(z) / rho_DE(0) = G_tau(z), computed from the Press-Schechter
collapsed fraction (> 1e8 Msun/h), lag tau, virial pressure p = -A f_lag'', energy conservation; zero above z = 30. Only tau with
A < 0 (positive dark energy today with the medium pushed out) are allowed. Shape computed on a fixed LambdaCDM background.
- P1: rho_DE = Ode G_tau(z); one new parameter tau (scanned 1 - 20 Gyr; background refitted at each).
- P2: rho_DE = Ode [f0 + (1 - f0) G_tau(z)]; two new parameters (compare with QCD, v283, -7.89, and particle-making rate, v310, -7.61).
## Criteria
- B1: P1's best is no worse than LambdaCDM (delta chi2 <= 0). Kill line: >= +9 for every tau. Expectation: FAIL (negative dark
  energy at z > 1 shortens the distances that DESI measures at z 1-2.3).
- B2: P2 beats LambdaCDM by delta chi2 <= -4 with pushed-out share (1 - f0) >= 0.1. Expectation: weak at best.
- Reported: best tau, w0, rho_DE ratio at z 0.5, 1, 2, 3; profile in tau.
## Recorded limits
As v311 (Press-Schechter, flat-space virial pressure, amplitude not derived); shape computed on a fixed background.
