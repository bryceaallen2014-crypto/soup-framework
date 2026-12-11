# v299 pre-registration: momentum "swerves" from Gyre's random grains vs the relic-neutrino bound (user's action-reaction idea)
Filed 10 Dec 2026 (23:20 CST) before computing. Option 1.

## Literature (read before filing)
Swerves (Dowker, Henson & Sorkin 2004; Philpott, Dowker & Sorkin 2009): random discreteness gives Lorentz-invariant momentum diffusion
on the mass shell with one constant k (energy^3). Bounds: k <= 1e-44 GeV^3 (lab hydrogen heating); k < 1e-61 GeV^3 for neutrinos with
m > 0.01 eV (relic neutrinos must stay cold; Kaloper & Mattingly 2006).

## Models
- S1 point particles hopping on grains (natural): k ~ m_P^3, or k ~ m^2 m_P (velocity kick of order 1 per Planck time).
- S2 Gyre (fields averaged over the smoothing length l_k, as light is): per smoothing time tau = l_k/c a fractional velocity kick
  delta = N^(-0.47) (v260's measured noise fall-off), N = (l_k/l_P)^4 events per smoothing 4-volume; k = m^2 delta^2 / tau.
  Neutrino m = 0.05 eV (heaviest, NU1 sum 0.0591 eV). Also exponent 0.5 (pure 1/sqrt N) as a sensitivity line.
## Criteria (computed in code/swerves.py)
- K1: S1 excluded if k / 1e-61 > 1e3. Expectation: excluded by ~1e100+ (known: naive swerves must be suppressed).
- K2: S2 - find the smallest smoothing length l_min with k(l_min) = 1e-61 GeV^3. Current Gyre window: 1e-31 - 1e-19 m (v260).
  PASS (window survives, narrowed) if l_min < 1e-19 m; FAIL if l_min >= 1e-19 m. Expectation: PASS, l_min ~ 1e-23 - 1e-22 m.
- Result if PASS: a sharpened Gyre statement - the smoothing length must lie in [l_min, 1e-19 m]; recorded as a window update.
## Recorded limits
S2's kick model (v260 exponent applied to momentum, one kick per smoothing time) is an estimate; neutrinos treated as Gyre point fields
smoothed at l_k; drift terms ignored.
