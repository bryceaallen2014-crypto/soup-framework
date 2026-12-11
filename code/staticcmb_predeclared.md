# v314 pre-registration: how loud is Gyre's "spacetime static"? Photon energy swerves vs the CMB blackbody
Filed 11 Dec 2026 (15:58 CST) before computing. User (15:49): "this sounds correct, what should we do to test it? Your choice."

## Literature (read before filing)
Dowker, Philpott & Sorkin (2009, arXiv 0810.5591): Lorentz-invariant discreteness makes massless particles diffuse and drift in
ENERGY (they stay on the light cone); the CMB's blackbody (deviations < 5e-5 of peak brightness, COBE/FIRAS) bounds the diffusion
constant k1 < 3e-44 kg m^2 s^-3 and drift |k2| < 1e-43 kg m^2 s^-3.
## Gyre's model (S2, same rule as v299 used for relic neutrinos)
Fields are smoothed over the smoothing length l_k; per smoothing time tau = l_k / c a photon's energy takes a fractional random kick
delta = N^(-0.47), N = (l_k / l_P)^4 (v260's measured noise fall-off). Over the time T since recombination the fractional energy
spread is s with s^2 = delta^2 T / tau (log-normal smearing, energy-independent; T = 13.7 Gyr).
## Method (code/staticcmb.py)
Smear a Planck spectrum with a log-normal of variance s^2; distortion Dist(s) = max |smeared - Planck| / Planck peak.
## Criteria
- C1 (current data): l_CMB = the smoothing length at which Dist = 5e-5 (FIRAS). The static survives if l_CMB < 1e-19 m (window
  open). Expectation: PASS, but the window's lower edge rises from 1.2e-22 m to ~1e-21 m (rough estimate made while drafting).
- C2 (prediction): a PIXIE-class mission at 5e-8 of peak (1000x FIRAS) probes up to l_PIX (Dist = 5e-8). The band [l_CMB, l_PIX] is
  where Gyre's static would show up as a CMB spectral smear - a failable target. Reported with its share of the (log) window.
- C3 (literature cross-check): Gyre's equivalent diffusion constant at the CMB peak energy, k1_eq = E delta^2 / (2 tau), at l_CMB,
  compared with Dowker-Philpott-Sorkin's 3e-44 kg m^2 s^-3 (same order expected; their shape differs: constant k1 vs constant
  fractional kick).
## Recorded limits
The fractional-kick rule for photons is Gyre's S2 estimate (v299), not derived for massless fields; expansion and redshift ignored in
the kick count (T = cosmic time); drift (k2) set to zero; log-normal smearing approximates the diffusion solution.
