# v257 pre-registration: how many radio sources to tell the one-bubble slip (A'', v246) from a global time slip (A')?
Filed 10 Dec 2026 before any computation.

## Setup
- Per-source polarization-angle scatter 45.9 deg (v222: sigma = 1.0 deg at N = 2111, sigma ~ 1/sqrt N).
- A'': a source at redshift z in direction n is rotated by 0.209 deg if it lies outside the bubble at emission (z > z_w(n)), else not;
  z_w(n) from the v246 geometry (same sampling: flat LambdaCDM, nucleation weighted by physical 4-volume after recombination,
  bubble contains us today). 300 bubble realisations x 400 directions.
- A': rotation 0.209 deg for z > z*, the same in every direction; z* chosen to best match each A'' realisation.
- Source redshifts: n(z) proportional to z^2 exp(-z/0.7), 0 < z < 4 (peak ~1.4; assumed, typical of radio-loud populations).
- Signal-to-noise: SNR = 0.209 sqrt(N f_mis) / 45.9, where f_mis is the fraction of sources whose rotation differs between A'' and the
  best-matching A'. Sources needed for 3 sigma: N_3 = (3 x 45.9 / 0.209)^2 / f_mis.

## Criteria
- R1: report the median and interquartile range of N_3 over bubble realisations.
- R2: compare with v222's forecast for detecting the step at all (4-6e5 sources): report the ratio.
- R3: report the fraction of realisations with N_3 < 1e6 (within reach of the same kind of survey).
