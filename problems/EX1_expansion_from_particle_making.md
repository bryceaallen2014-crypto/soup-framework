# EX1: does making particles drive the expansion? (user idea, 11 Dec 2026 14:21)
User: energy drives expansion; new particles (Schwinger-level events) need the medium to expand to make room, and once made they stay;
the medium is held very tightly and resists; stars and black holes, where this happens constantly, may drive the expansion.
Reading: a tightly held medium = tension = negative pressure, the ingredient that ACCELERATES expansion (ordinary energy decelerates
it). Precedent: Prigogine et al. 1989 (irreversible particle creation acts as negative pressure); later matter-creation cosmologies.

## v309 (pre-registered, code/makede_predeclared.md, SHA on file; code/makede.py, makede.json): dark energy tracks particle-making - FAIL
Dark energy proportional to the cumulative stellar mass formed (Madau-Dickinson history; black-hole growth has the same shape):
F = 0.83 (z 0.5), 0.62 (z 1), 0.25 (z 2), 0.15 (z 2.5), 0.09 (z 3). Fit to DESI DR2 BAO + Planck + Pantheon+ (as v283).
- P1 FAIL, kill line crossed: all dark energy from particle-making gives delta chi2 +54.0 vs LambdaCDM (BAO +17, CMB +8, SN +29):
  excluded at >7 sigma. Too little dark energy at z > 1.
- P2 FAIL: with a constant floor plus a growing part, the best fit is pure floor (f0 = 1.00, LambdaCDM). The growing share is
  <= ~25% at 2 sigma (profile delta chi2 4 near f0 0.72-0.75).
- Energy budget (reported): the tension would have to be ~1.4e5 x all starlight ever emitted.
Reading: the data want dark energy that was, if anything, LARGER in the past around z ~ 0.5 (v283), not one that grows as stars and
black holes accumulate. Particle-making can be at most a minor (<~25%) part of dark energy.

## v310 (pre-registered, code/ratede_predeclared.md, SHA on file; code/ratede.py, ratede.json): tension tracks the RATE and relaxes - PARTIAL (Q2 PASS)
Dark-energy tension built at the star-formation (= black-hole growth) rate and relaxing with time constant tau.
- Q1 FAIL, not killed: pure rate model (no constant part) is best at tau ~ 20 Gyr with delta chi2 +0.80 vs LambdaCDM (one parameter).
  Short tau is hopeless (+150 to +1190: far too much dark energy near the star-formation peak).
- Q2 PASS: constant floor + rate part: delta chi2 -7.61 vs LambdaCDM (floor 0.52, rate share 0.48, tau 12 Gyr) - tied with the adopted
  QCD model (-7.89, also two parameters). Rate share > ~0.06 at 2 sigma (the script's 0.4 "max" was a grid bug; corrected in json).
- Its shape: dark energy rises ~7% from today to z ~ 0.5 (the star-formation peak, delayed), then fades: 0.99 (z 1), 0.73 (z 2),
  0.65 (z 2.5), 0.60 (z 3). The QCD model fades much further: 0.43 (z 2.5), 0.28 (z 3).
Reading: the user's idea survives in its relaxing form and fits as well as QCD dark energy. The two make different high-redshift
predictions, so data at z 2-3 (DESI Lyman-alpha, later surveys) can separate them. Costs: one relaxation time (~age of the universe)
and the energy multiplier (~1e5 x starlight) - the tension per particle made is not derived.

## CLOSED (user, 11 Dec 2026 15:53)
Dark energy recorded as the uniform tension of the 2D-3D boundary through all space (constant, w = -1, value an input; v313).
Particle-making (rate-and-relax, v310) is carried as a rival explanation for any confirmed drift; the cumulative version is excluded (v309).
