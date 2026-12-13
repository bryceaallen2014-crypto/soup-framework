# SEA-T3 hde - RESULT (13 Dec 2026). Pre-registration sea/hde_predeclared.md (SHA-256 fed41a17..., commit 6ad930c, pushed
# before the DESI numbers were looked up). Code: sea/code/hde.py. Data: DESI DR2 (arXiv:2503.14738, eqs 26-28).

## Verdict: FAIL (all three data combinations, all three correlation choices)
Prediction (c = 1, Omega_de = 0.685): w0 = -0.885, wa = +0.231 (0.68 / 0.70 give the same to 0.01).
| data | w0 | wa | HDE dchi2 (rho -0.8 / -0.9 / -0.95) | Lambda-CDM dchi2 |
|---|---|---|---|---|
| DESI+CMB+Pantheon+ | -0.838 +- 0.055 | -0.62 +0.22 -0.19 | 28.9 / 51.2 / 96.4 | 8.7-9.3 |
| DESI+CMB+Union3 | -0.667 +- 0.088 | -1.09 +0.31 -0.27 | 20.6 / 27.8 / 43.4 | 14.4-15.0 |
| DESI+CMB+DESY5 | -0.752 +- 0.057 | -0.86 +0.23 -0.20 | 28.4 / 42.2 / 70.8 | 19.1-20.5 |
All > 11.8 -> FAIL. Calibration: the Lambda-CDM column matches DESI's own 2.8-4.2 sigma preference, so the approximation is sane.
Reported, not scored: the best c (rho = -0.9) is 0.80 and still gives sum dchi2 = 68. In this model wa > 0 for EVERY c, while DESI
wants wa < 0: the failure is structural, not a tuning issue.

## What survives
The SIZE argument (pressure_brainstorm.md): dark energy / Planck density ~ (grain / patch)^2 ~ 1e-122 holds as an order-of-magnitude
interpretation. The BEHAVIOUR (future-event-horizon cutoff) is ruled out.
