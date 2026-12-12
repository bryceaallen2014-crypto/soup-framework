# v330 pre-registration: growth tie-break among the four mechanisms that fit DESI's peak-and-settle shape
Filed 11 Dec 2026 (19:00 CST) before computing. User option 2 (18:45).

## Models (best fits from their own runs; background h, omega_b, omega_c refitted where the json lacks them)
LambdaCDM; QCD (v283); particle-making rate (v310: f0 0.520, tau 12.12 Gyr); 4 Dec clumping + dark-matter drain (v325 refit,
code/step3/drivers.py kind 'c'); overshoot-and-settle (v328: z_th 6.0, T 10.54 Gyr, zeta 0.603).
## Growth (code/growthtb.py, written for this test, the same for all models)
Linear growth: delta'' + (2 + dlnE/dlna) delta' = 1.5 Omega_cl(a) delta (in ln a), with Omega_cl the CLUSTERING matter fraction
(baryons + dark matter as the model has it; the 4 Dec model's drained dark matter is removed). Amplitude fixed at early times (all
models share the CMB era): sigma8(z) = A D(z), D -> a deep in matter domination, A set so that Planck LambdaCDM (h 0.6736, omega_c
0.1200) gives sigma8 = 0.811. Data: SDSS DR16 f sigma8 at z = 0.38, 0.51, 0.698, 1.48 (covariance blocks, as the Dec 3 joint fit) and
DES Y6 S8 = 0.789 +- 0.012 (S8 = sigma8 sqrt(Omega_m/0.3)).
## Criteria
- G1: growth chi2 for each model; tie-break winner = lowest growth chi2. DECISIVE if the best and worst of the four mechanisms differ
  by >= 4 in growth chi2; otherwise "growth cannot separate them yet".
- G2 (reported): total = background delta chi2 + growth delta chi2 (both vs LambdaCDM), and S8 for each.
- Expectation: the 4 Dec model (10% less dark matter, lower S8) fits DES S8 best; others close to LambdaCDM.
## Recorded limits
Linear growth, no scale dependence; sigma8 amplitude tied to the early universe without each model's transfer-function change
(omega_c differences of ~1% ignored); dark-energy perturbations ignored.
