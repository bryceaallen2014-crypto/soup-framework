# v318 pre-registration: does CMB polarization narrow the "spacetime static" window (prediction 8) further?
Filed 11 Dec 2026 (16:18 CST) before computing. User option 4 after v317.

## Literature (read before filing)
Contaldi, Dowker & Philpott (2010, arXiv 1001.4545): Lorentz-invariant random diffusion of photon polarization; diffusion
depolarizes by exp(-mu); with CMB polarization data (DASI, CBIpol, Boomerang, WMAP5, BICEP, QUaD) mu_150GHz < 0.024 (95%). Their rates
scale as 1/frequency.
## Gyre's rule (as v299, v314)
Per smoothing time tau = l_k/c the polarization angle takes a random kick of size delta = N^(-0.47) (same fractional size as the
energy kicks of v314). Angle variance after time T: sigma^2 = delta^2 T / tau = s^2 (v314's energy-smear variance). Linear
polarization rotates as 2 x angle, so the depolarization is exp(-2 sigma^2): mu = 2 s^2. Frequency-independent (unlike 1/nu).
## Criteria (code/staticpol.py)
- P1: the polarization edge l_pol (mu = 0.024) compared with v314's spectral edge 1.18e-21 m. NARROWS if l_pol > 1.18e-21 m.
  Expectation: does NOT narrow (mu at the spectral edge ~ 2 x 8e-6 = 1.6e-5, ~1500x under the bound).
- P2 (reported): mu at the spectral edge vs a future sensitivity of ~1e-3 (an optimistic CMB-S4/LiteBIRD-class depolarization limit):
  can polarization ever see Gyre's static in the allowed window?
- Reported signature: Gyre's depolarization is the SAME at all frequencies (Contaldi et al.'s model: 1/nu) - a way to tell them apart if
  either is ever seen.
## Recorded limits
Angle kicks assumed equal in size to energy kicks (S2 rule, not derived for polarization); CMB photons' travel time = cosmic time.
