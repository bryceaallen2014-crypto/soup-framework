# v324 pre-registration: Everpresent Lambda (dark energy fluctuating with the randomness of the spacetime events) vs DESI DR2 + Planck + Pantheon+
Filed 11 Dec 2026 (17:00 CST) before computing. User option 1 (16:53). Fork: v313's constant boundary tension vs a fluctuating one.

## Literature (read before filing)
Sorkin (1987-): random spacetime events make Lambda fluctuate around ~1/sqrt(spacetime volume) ~ H^2 today. Zwane, Afshordi & Sorkin
(2017) Model 2: Omega_de(lambda) = tanh(OmegaHat(lambda)), lambda = ln a, OmegaHat a zero-mean Gaussian process with covariance
alpha^2 exp(-mu (lambda1 - lambda2)^2 / 2); best fit alpha = 0.8824, mu = 0.9804; fit Planck 2015 + BAO as well as LambdaCDM (chi2
11335.2 vs 11334.6); LambdaCDM is an atypical realization of the model. Das, Nasiri & Yazdi (2023): Model 1 fits supernovae better
for a few seeds but struggles with the CMB.
## Method (code/everpresent.py; data and likelihood as v283/v309-v313, compressed CMB)
Model 2 with the published alpha, mu. Each realization: draw OmegaHat on a grid in ln a (z <= 1200), condition it on today's value
artanh(1 - Omega_m - Omega_r) (flatness), dark energy density = Omega_de/(1 - Omega_de) x (matter + radiation), so E^2 = (matter +
radiation)/(1 - Omega_de). 500 realizations with the LambdaCDM background parameters; the 10 best are refitted (h, omega_b, omega_c).
## Criteria
- E1 (typical universe): median delta chi2 (vs LambdaCDM) of the 500 realizations <= +9. Expectation: FAIL.
- E3 (is our universe an acceptable draw?): fraction of realizations with delta chi2 <= +9 (before refit). VIABLE if >= 5%;
  DISFAVOURED if 0.1-5%; EXCLUDED if < 0.1%. This is the graded verdict.
- E2 (reported, not evidence): the best refitted realization's delta chi2 (choosing a seed is fitting a free function).
## Recorded limits
Compressed CMB (R, l_A, omega_b) with dark energy at z > 1200 clamped to its z = 1200 value in the sound horizon (approximation);
perturbations ignored; only Model 2 at the published alpha, mu; background not refitted for the 490 non-top realizations (makes E3
slightly conservative).
