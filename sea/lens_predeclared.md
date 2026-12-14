# SEA-T9 lens - can ONE window-lens law (S12a) restore both quark families to the leptons' 45 deg balance?

Pre-registered 13 Dec 2026 (20:35 CT), before computing.
## Model (fixed)
Observed sqrt-mass amplitude of quark k = true amplitude x magnification g(m_k); leptons have no lens (g = 1). True amplitudes are
balanced: Q_true = sum r^2 / (sum r)^2 = 2/3 (45 deg). Overall factors in g cancel (only ratios matter). One strength per law,
SHARED by all six quarks.
## Laws (three tries)
- P (power, either direction): g = m^p. p > 0 = raindrop (heavier = smaller window = more magnified); p < 0 = inverse (lighter
  magnified more, like the constituent-mass cloud). Then r_k = m_k^(1/2 - p).
- L+ (raindrop, linear): g = 1 + k m / m_top, k >= 0.
- L- (inverse, linear): g = 1 + k (1 MeV) / m, k >= 0.
## Procedure
For each law and each mass set (S1 quoted PDG 2024; S2 run to 91 GeV - values and relative errors as in tilt_predeclared.md), solve
the strength separately for the up-type family (k_up) and the down-type family (k_down) so that each reaches Q_true = 2/3;
Monte Carlo the mass errors (2e4 draws). Report medians and the 95% interval of D = k_up - k_down (and for P, of p_up - p_down).
## Verdict per law
- PASS (consistent): solutions exist for both families and 0 lies inside the 95% interval of D in BOTH mass sets.
- FAIL: no solution for a family, or 0 outside the interval in either set.
- Strength of a pass: report the 95% interval width relative to the median strength (a pass with a very wide interval is weak).
Three laws were tried: a single pass is evidence only if it is also tight (interval width < 25% of the strength); otherwise
"consistent, not significant". No criterion will be changed after computing.
