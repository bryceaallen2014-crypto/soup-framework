# v271 pre-registration: how often will branch H's tidal-heating test be runnable? (spin census, literature arithmetic)
Filed 10 Dec 2026 after reading the sources below, before writing the verdict. Follows v270 (H suppresses tidal heating >= 80% only for
a < 0.733; 50% at 0.872; nothing for a >= 0.93).
Literature read (disclosed): GWTC-4.0 population (arXiv 2508.18083): faster-spinning BBH component peaks at chi_A = 0.35, 99th
percentile 0.92 (+0.04 / -0.08); O3: most spins chi <~ 0.4. Babak et al. 2017 (arXiv 1704.00009): EMRI model "a98" puts most massive
black holes at a ~ 0.98; other models use spin 0 / 0.5 / 0.9 for rates. Reynolds 2013 (arXiv 1302.3260, 1307.3246): X-ray reflection finds
a large fraction of rapidly spinning SMBHs (a > 0.9; biased to luminous sources), with hints of slower spins at M > 5e7 and M < 2e6 Msun.
Tidal heating measurability rises with spin (enters at 2.5PN x spin^2-ish for spinning, 4PN for non-spinning; v265 sources) - qualitative.

## Criteria
- C1 (3G, stellar BBH): fraction of black holes with spin below 0.9 (H testable) - read off GWTC-4.0. PASS if > 90%.
  Expectation: ~99%.
- C2 (3G sweet spot): the window where H's suppression is large AND tidal heating is measurable - roughly 0.5 <~ a <~ 0.85 (v270:
  90%-60% suppression). PASS if GWTC-4.0 gives non-negligible weight there (the faster component's distribution reaches past 0.5).
  Expectation: PASS (peak 0.35, broad, reaching 0.92 at the 99th percentile).
- C3 (LISA EMRIs): is there a plausible population with a sizeable fraction (> 20%) of hosts below a = 0.9? PASS if at least one
  literature model or observation supports it; record that the "a98" model makes LISA blind to H. Expectation: model-dependent -
  PASS on the X-ray hint of slower spins at M < 2e6 Msun (LISA's mass range), FAIL under "a98".
- Overall: the test is runnable often in 3G data; in LISA only if massive-black-hole spins are not near-maximal. LISA's own EMRI spin
  measurements (sub-percent) will say which.

## Recorded limits
Population distributions are reported shapes, not posterior samples; no detection-weighted selection modelled; measurability vs spin
qualitative.
