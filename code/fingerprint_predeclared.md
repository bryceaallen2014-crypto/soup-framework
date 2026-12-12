# v333 fingerprint — can anything except S8 / BAO tell the three dark-energy-only mechanisms apart?

Pre-registered 11 Dec 2026, before any computation. Follows v332 (E2 FAIL: QCD, particle_rate, overshoot within 0.5% in S8,
f sigma8 and BAO).

## Models (frozen)
QCD, particle_rate, overshoot exactly as rebuilt in v330/v332 (growthtb.py fits). LCDM fit for reference.

## Fingerprints (each with an assumed future precision, stated in advance)
- F1 early expansion: H(z) at z = 3, 4, 5 (21-cm intensity mapping / high-z Lyman-alpha). Assumed sigma 1% per point.
- F2 dark energy's rate of change today: w0 = -1 + (1/3) dln rho_DE / dln(1+z) at z = 0 (Euclid + DESI final + Rubin SN).
  Assumed sigma(w0) = 0.02.
- F3 redshift drift over 20 years: dv = c H0 dt [1 - E(z)/(1+z)] at z = 0.5 (SKA-class) and z = 3, 4 (ELT/ANDES).
  Assumed sigma 1 cm/s at every redshift (generous).
- F4 late ISW amplitude: proxy A = integral_0^3 |d[(1+z) D(z)]/dz| dz (D normalised to 1 at z = 30, matter era), ratio to LCDM.
  Assumed sigma 10% (future ISW x galaxy cross-correlation).

## Separation rule
A pair is separated by a fingerprint if |difference| >= 3 x assumed sigma.

## Criteria
- N1: PASS if all three pairs (QCD|rate, QCD|overshoot, rate|overshoot) are separated by at least one fingerprint;
  PARTIAL if one or two pairs; FAIL if none.
- Report the largest separation (in sigma) for each pair.
- Not tested here (stated in advance): micro-physical couplings (axion, varying constants, dark-energy clustering). Gyre's dark
  energy is a uniform boundary tension, so none of the three carries such a coupling in the model as built.
No criterion will be changed after computing.
