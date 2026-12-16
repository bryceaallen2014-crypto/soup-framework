# Pre-registration: SEA-T12 (neutrino and cosmic-ray check of S24/S25) and SEA-P10 (Higgs standoff)
Written 15 Dec 2026, 22:33 CT, BEFORE looking up any neutrino or cosmic-ray Lorentz-violation limit (blind for T12).
Hashed in code/soup_predictions_SHA256.txt.

## Inputs fixed in advance
- Grain: E_grain = E_Pl / 2.096 = 5.8e18 GeV (CORE S4e).
- S24 + fix (a) (adopted 22:26 on the user's "do all"): the calm condensate is mirror/CPT symmetric, so the LINEAR (n=1,
  CPT-odd, dimension-5) speed change is forbidden; the leading effect is QUADRATIC (n=2): v/c - 1 ~ xi (E / E_grain)^2,
  xi of order one (|xi| between 0.1 and 10), sign not fixed by the picture.
- S25: the frame shows only when a knot's standoff flow tears (threshold / drag effects), not at lower energy.

## SEA-T12 (blind)
For each published 95% CL lower bound on a quadratic Lorentz-violation scale (E_QG,2, or an equivalent coefficient converted to
E_QG,2 with xi = 1) from (i) astrophysical neutrinos (IceCube or similar) and (ii) ultra-high-energy cosmic rays (Pierre Auger,
Telescope Array, or analyses of their data), in whichever particle sector the bound applies:
Let R = E_grain / bound (for n = 2, an allowed |xi| up to R^2).
- PASS if R >= sqrt(10) (xi up to 10 allowed).
- MARGINAL if 1/sqrt(10) <= R < sqrt(10) (only part of the order-one range allowed; record which sign/sector).
- FAIL if R < 1/sqrt(10) (even xi = 0.1 excluded in that sector).
Use the strongest bound found per sector; report the sources. If a bound is only for one sign (sub- or superluminal), the
verdict applies to that sign only, and the picture survives overall if the opposite sign is allowed in that sector.

## SEA-P10 (standing prediction)
The Higgs standoff around knots is the Standard Model amount: the standoff distance s of S25 satisfies s << 1.6e-18 m (the
Higgs reach), since a larger standoff would remove the electron's Higgs grip (S5c-2) and its mass. So the Higgs-mediated
electron-nucleus force in isotope-shift (King-plot) spectroscopy, and the Higgs couplings measured at colliders, equal the
Standard Model values.
KILL: a Higgs-mediated isotope-shift term, or a light-fermion Higgs coupling (electron, u, d, s), established at >= 5 sigma to
differ from the Standard Model value. Not distinctive (same as the standard expectation).
