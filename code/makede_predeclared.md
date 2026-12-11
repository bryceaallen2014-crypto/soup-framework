# v309 pre-registration: does dark energy track cosmic particle-making (stars, black holes)?
Filed 11 Dec 2026 (14:35 CST) before any fit. User idea (14:21): energy drives expansion; making new particles (Schwinger-level events,
stars, black holes) has to make room in a tightly held medium, so places where this happens constantly drive the expansion.

## Reading in equations
A tightly held medium = tension = negative pressure, the ingredient that accelerates expansion (Prigogine et al. 1989: irreversible
particle creation acts as a negative pressure). If the tension is built up by particle-making and then stays ("once it is there, it
is there"), the dark-energy density tracks the CUMULATIVE amount made: rho_DE(z) = rho_DE0 F(z), F(0) = 1.
F_* = fraction of today's stellar mass already formed by z (Madau & Dickinson 2014 star-formation history, integrated in time). Black
hole growth follows the same history to within a constant ratio (Madau & Dickinson 2014), so F_* covers both. Shape (computed while
drafting): F_* = 0.62 (z 1), 0.25 (z 2), 0.15 (z 2.5), 0.09 (z 3).
## Models (code/makede.py; data, likelihood and fitter as v283: DESI DR2 BAO + Planck compressed CMB + Pantheon+)
- M1 (pure particle-making): rho_DE = Ode F_*(z); no new parameter (h, Omega_b h^2, Omega_c h^2 refitted).
- M2 (floor + particle-making): rho_DE = Ode [f0 + (1 - f0) F_*(z)], 0 <= f0 <= 1 (f0 = 1 is LambdaCDM); one new parameter.
## Criteria
- P1: M1 must be no worse than LambdaCDM (delta chi2 <= 0). Expectation: FAIL (dark energy too weak at z ~ 2.3, where DESI's
  Lyman-alpha BAO sits). Kill line: delta chi2 >= +9 excludes "all dark energy from particle-making" at 3 sigma.
- P2: M2 must prefer a growing part: best f0 < 0.9 AND delta chi2 <= -4 vs LambdaCDM. Expectation: FAIL (DESI prefers dark energy
  that is LARGER in the past around z ~ 0.5, the opposite sign; v283).
- Reported: the 2-sigma upper limit on the growing share (1 - f0); the energy multiplier needed (dark energy / starlight energy,
  ~1e5: Omega_DE 0.69 vs radiated starlight ~5e-6 of critical); M2 vs the adopted QCD model (v283, delta chi2 -7.89).
## Recorded limits
Star-formation history is an input with ~20-30% uncertainty in shape; F tracks stellar MASS formed (cumulative), not light; Schwinger-
level events in the lab are negligible; perturbations ignored (background fit only), as in v283.
