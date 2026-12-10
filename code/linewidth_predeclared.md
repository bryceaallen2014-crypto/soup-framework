# v270 pre-registration: does spin broaden branch H's absorption lines enough to hide them? (arithmetic)
Filed 10 Dec 2026 before computing. Follows v265 (Schwarzschild: lifetime width Gamma M ~1-2.5e-3, f_abs 4-9%, ">= 91% suppression";
LISA EMRIs and loud high-spin 3G binaries decisive). v265 treated the spin dependence only qualitatively.
Literature read for this test (disclosed): Hod, arXiv 1909.04057 (Kerr emission lines blend, width/spacing >~ 1, for a >~ 0.9);
Coates, Voelkel & Kokkotas, arXiv 1909.01254 (spin increases natural widths); Luo & Zhang, arXiv 2404.10742 (quoting the fit of
Datta & Phukon 2021: Gamma = (1.005/M) exp(-6.42 + 1.8 a^2 + 1.9 a^12 - 0.1 a^14); line spacing Delta omega = alpha kappa / (8 pi),
kappa = sqrt(1-a^2) / (2M (1 + sqrt(1-a^2))); lines overlap for a >= 0.943).

## Criteria (alpha = 4 ln 3, branch H)
- L1: zeta(a) = Gamma / Delta omega and f_abs(a) = min(1, (pi/2) zeta) on a grid a = 0 - 0.999. Check: a = 0 reproduces v265 (f_abs ~0.06).
- L2: the spin a_80 below which H still suppresses tidal heating by >= 80% (f_abs <= 0.2), and a_50 (f_abs = 0.5).
- L3 (does v265's decision survive?): v265's deciding cases: (i) 3G binary with component spins 0.8 (Mukherjee-Datta example);
  (ii) LISA EMRI around a rapidly spinning massive black hole (a = 0.9 and a = 0.99 as typical "rapid"). PASS for a case if
  f_abs(a) <= 0.2 there. Expectation: (i) PASS (a = 0.8 inside the narrow-line range); (ii) a = 0.9 borderline, a = 0.99 FAIL
  (lines blended, H looks like a classical horizon) - v265's LISA claim must then be restricted to moderate spins.
- L4 (consequence): restate branch H's prediction with its spin window.

## Recorded limits
Lifetime (Hawking) width only; the fit is Datta & Phukon's; Lorentzian average for f_abs; tidal-heating measurability at moderate spin
taken from v265's sources qualitatively (it falls with spin).
