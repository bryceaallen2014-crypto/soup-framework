# SEA-T3 hde - the sea's tension as holographic dark energy (pressure brainstorm, part 2) vs DESI DR2.

Pre-registered 13 Dec 2026 (16:28 CT), before the DESI numbers are looked up in this session and before w0, wa are computed.
Disclosure of prior exposure: from general knowledge I recall DESI DR2 (2025) prefers w0 > -1 with wa < 0 (roughly w0 -0.7 to
-0.85, wa -0.6 to -1.1), and I estimated in my head that c = 1 holographic dark energy gives wa of order +0.2. The likely
direction (FAIL) is therefore already suspected; this run fixes the precise answer.

## Model (fixed)
Li (2004) holographic dark energy: rho_de = 3 c^2 M_P^2 / L_eh^2, L_eh = future event horizon, flat universe, c = 1 (Sea:
uniform incompressible tension saturates the capacity). Standard results for this model:
  w(a) = -1/3 - (2 / (3c)) sqrt(Omega_de(a)),   dOmega_de/d ln a = Omega_de (1 - Omega_de) (1 + (2/c) sqrt(Omega_de)).
CPL mapping at a = 1: w0 = w(1); wa = -dw/da at a = 1 = (1 / (3 c sqrt(Omega))) Omega (1 - Omega) (1 + 2 sqrt(Omega)/c).
Input: Omega_de0 = 0.685 (Planck 2018); also reported for 0.68 and 0.70.

## Data
DESI DR2 BAO w0waCDM constraints (2025) combined with CMB and each supernova sample: Pantheon+, Union3, DESY5. Means and 1-sigma
errors as published; correlation between w0 and wa as published if available, otherwise rho = -0.9 (also -0.8 and -0.95 shown;
the verdict must hold for all three).

## Criteria
For each data combination: Delta chi^2 of the predicted (w0, wa) from the published mean (2D Gaussian).
- PASS: Delta chi^2 < 6.18 (inside 2 sigma) in all three combinations.
- FAIL: Delta chi^2 > 11.8 (outside 3 sigma) in all three.
- MIXED otherwise.
Reported, not scored: the Lambda-CDM point (-1, 0) for comparison; the value of c that would best fit (c is NOT allowed to be
tuned for the verdict).
No criterion will be changed after computing.
