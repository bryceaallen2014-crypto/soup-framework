# DM1: is Gyre's mirror sector the dark matter? (user option 1, 11 Dec 2026 15:57; idea from 15:22: dark matter as a mirrored
# version of ordinary matter)

## What Gyre already has
v224 (chirality): a discrete bulk can carry one-handed fermions only if anomalies cancel; then every Standard Model fermion has a
MIRROR partner (opposite handedness), gapped at the grain scale by symmetric mass generation (SMG). So Gyre already contains a hidden
copy of every fermion, at about the grain (Planck) mass, ~1e18 - 1e19 GeV.

## Literature (read before writing)
Planckian Interacting Dark Matter (PIDM; Garny, Sandora, Sloth 2015; Garny, Palessandro, Sandora, Sloth 2017): very heavy particles
coupled only by gravity can be the dark matter, produced by gravitational scattering in the hot plasma after inflation, for masses
from ~1 TeV up to the GUT scale (~1e16 GeV), IF the reheating temperature is high enough. Above that the production shuts off: a
particle much heavier than the plasma temperature is made only with a Boltzmann factor ~exp(-2m/T_rh). Charged PIDM variants exist.

## The three questions (kill tests)
- M1 (production): can grain-scale mirror states (m >= 1e18 GeV) be made in the right amount? The hottest the universe can have been
  after inflation is set by the inflation scale: r < 0.036 (BICEP/Keck) -> H_I < 4.7e13 GeV -> T_rh <= 0.25 sqrt(m_P H_I) ~ 2.7e15
  GeV. Gravitational production during inflation needs m <~ H_I. Both are 1e3 - 1e6 below the mirror mass.
- M2 (charge): SMG mirror partners carry the same gauge charges as their Standard Model twins (opposite handedness). Stable charged
  relics are excluded by heavy-isotope searches; only neutral mirror bound states could be dark matter.
- M3 (what would work): mirror states at <= ~1e16 GeV (PIDM range). Gyre's only lower scale is the smoothing length, 1.2e-21 -
  1e-19 m, i.e. ~2 - 160 TeV - inside the PIDM range, but charged mirror fermions at TeV - 100 TeV with Standard Model charges would
  have been produced at colliders or in the early universe and are excluded unless neutral.
## Pre-registered test: v315 (code/mirrordm.py, code/mirrordm_predeclared.md)

## v315 result (code/mirrordm.py, mirrordm.json): FAIL - the grain-scale mirror sector cannot be the dark matter
- M1 FAIL: hottest allowed reheating T_rh <= 6.0e15 GeV (H_I <= 4.7e13 GeV; the pre-registration's ~2.7e15 used the reduced Planck
  mass - the larger value is used, which is more generous). Even with a prefactor 1e10 x too generous, mirror states at 1e18 GeV reach
  at most Omega h^2 ~ 1e-135 (freeze-in) and 1e-58049 (during inflation); at the Planck mass, 1e-1760. Never made.
- M2 (reported): mirror partners carry Standard Model charges; even if made, only neutral bound states could serve.
- M3 (reported): heaviest mirror mass that could be made in the right amount: ~7e16 GeV (generous). Gyre's smoothing scale
  corresponds to ~2 - 160 TeV (inside the PIDM range) - but charged mirror fermions there are excluded; a NEUTRAL mirror state gapped
  at the smoothing scale is the only opening, and Gyre has no rule that makes one.
Reading: the mirror sector Gyre needs for chirality sits ~1e3 above anything the early universe could make, so it is invisible and
harmless, but it is not the dark matter. Dark matter stays an input (borrowed cold dark matter).

## CLOSED (user, 11 Dec 2026 16:30)
Dark matter is an input (borrowed cold dark matter); the mirror sector stays chirality-only.
