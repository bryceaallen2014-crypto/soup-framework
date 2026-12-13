# v347 dmmass — DIP1-T3: does Gyre single out a mass for a condensate (fuzzy) dark matter of shallow dips?

Pre-registered 13 Dec 2026 (00:50), before computing.

## Window (literature, read 12 Dec)
Wave-like dark matter must have m >= ~2e-21 eV (Leo II stellar kinematics 2.2e-21; Hubble Frontier Fields 1.5e-21), and shows
galaxy-scale wave behaviour only for m <= ~1e-19 eV. Window W = [2e-21, 1e-19] eV.

## Gyre's own scales (fixed now; no fitted inputs)
m_H = hbar H0 (H0 67.4) - horizon scale; m_L = rho_Lambda^(1/4) (Planck 2018) - dark-energy scale; m_P = Planck mass / 2.096 -
ledger-cell scale; m_s1 = hbar c / 1.18e-21 m and m_s2 = hbar c / 1e-19 m - the two ends of the smoothing window (v314).
Candidates: the 5 scales (SINGLE) and the 10 geometric means of pairs (PAIR) - 15 in all.

## Criteria
- PASS (Gyre predicts the dark-matter mass) if a SINGLE scale lands in W.
- COINCIDENCE (recorded, not a prediction) if only a PAIR mean lands in W. Look-elsewhere stated now: 15 candidates spread over
  ~60 orders of magnitude with a 1.7-order window give a ~40% chance of some pair landing in W by luck.
- FAIL otherwise. Reported: every candidate, its distance from W in orders of magnitude.
No criterion will be changed after computing.
