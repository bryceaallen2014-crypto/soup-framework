# v214 pre-registration: is reading C's ratio R robust to the soup's own fluctuating dark energy? (numerics)
Date 2026-12-09 19:50. Claude, own intuition.
Model: background = LambdaCDM plus a fluctuating dark-energy term delta(N) = eps * rho_total(N) * X(N), X a smooth Gaussian random
process with unit rms and correlation length 1 e-fold (everpresent-Lambda-like: fluctuations track the dominant density).
For each realization solve phi'' + (3 + dlnH/dN) phi' = 3 beta Omega_m and compute R = rotation(z = 8) / rotation(z = 1100).
eps = 0.01, 0.03, 0.1, 0.3; 300 realizations each (reject realizations with H^2 <= 0).
PASS if the middle 95% of R stays within 0.25-0.35 for eps <= 0.03 (roughly the amplitude everpresent-Lambda fits allow); record
how far R can move at larger eps (a fluctuating history could mimic or spoil the C vs A distinction).
