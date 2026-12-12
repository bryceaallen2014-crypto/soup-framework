# DE6: the size of dark energy from the ledger (design note, 11 Dec 2026, after v334)

User's question (11 Dec, 20:19): did the "reactor" ever give Gyre a mechanism for the amount of dark energy, where other models
just have a number? Answer so far: no. v327 (reactor going critical) fit no better than LambdaCDM; v328 (overshoot) only works with
the switch pushed to its edge; v309, v313, v324 tried to derive the value and failed. Gyre says what dark energy IS (the uniform
tension of the 2D-3D boundary, so w = -1) but takes its size from measurement. DE6 tries the one untried route: derive the
tension's size from the ledger itself, the way the area step 4 ln 3 was derived.

## The target
rho_Lambda ~ 5.8e-27 kg/m^3, about 1e-123 of the Planck density (Planck 2018 + DESI DR2 Omega_Lambda h^2 ~ 0.31). In energy
terms, rho_Lambda^(1/4) ~ 2.3 meV. Any route must reach this with no fitted number and keep it constant in time (w = -1).

## What the ledger offers
- Cell spacing 2.096 l_P, three states per cell, area step 4 ln 3 per cell (fixed, derived).
- Horizons everywhere (dark energy reading of v313: local horizons through all of space), smoothed over the window
  1.2e-21 - 1e-19 m (v314).
- Random 4D grain sprinkling (causal-set grains): Poisson statistics.

## Routes, with the arithmetic done in advance
1. Tension per cell at the Planck scale. sigma ~ E_P / (cell area); rho = sigma x (horizon area per volume) ~ sigma / l_s.
   With l_s in the smoothing window this is ~1e105 - 1e108 times too large. Dead on arrival unless something suppresses it.
2. Exponential suppression. A cell contributes tension only with probability 3^(-n) (a ledger "record" needing n cells to agree).
   Hitting 1e-123 needs n ~ 250 (with the l_s factor, n ~ 226-232). Predictive ONLY if n comes from geometry (e.g. cells per
   smoothing length, per knot, per causal diamond), never fitted. Kill: no geometric n lands within +-1 of the needed value.
3. Square-root imbalance (Sorkin-like, but frozen). The three-state ledger on a horizon of N cells has a net imbalance ~ sqrt(N)
   (random walk). Energy sqrt(N) E_P spread over the enclosed volume gives rho ~ rho_P (l_P / R)^2 ~ M_P^2 H^2 for R ~ the Hubble
   radius: the RIGHT ORDER (1e-122), with a coefficient computable from trit statistics (variance 2/3 per uniform trit) and the
   cell area. Problems: (a) it scales with the horizon, so it drifts with H unless frozen; v313 already killed the drifting
   own-horizon version (+47.3); (b) the fluctuating 4D version is v324 (excluded). Only a version frozen to a FIXED length
   survives - and then that length must be derived (de Sitter future horizon is circular: it gives c^2 = 1 for any input).
4. Two-scale geometric mean. rho_Lambda^(1/4) ~ 2.3 meV sits near sqrt(m_P x something) or the neutrino scale (0.05 eV) only
   by numerology. Recorded as a trap: allowed only if the second scale is already in Gyre with its own derivation.

## Proposed test (pre-register before running)
DE6-T1: compute routes 2 and 3 with Gyre's own numbers only (2.096 l_P, ln 3, trit variance, smoothing window ends, Planck
values), list every geometric integer n route 2 can use (cells across l_s, across a proton-size knot, per causal diamond of size
l_s), and the frozen-length candidates for route 3 (l_s, knot size, BBN-era horizon when the grains froze, v297).
- PASS: some route gives rho_Lambda within a factor 2 with zero fitted inputs and a constant value (w = -1).
- PARTIAL: right order (within 1e+-3) with one choice that could be fitted.
- FAIL: nothing within 1e+-10.
Expectation: route 3 gives the right order but needs a frozen length Gyre does not fix; route 2 needs n ~ 230 that no geometry
picks out. Likely outcome: PARTIAL or FAIL, i.e. the size stays an input - but a route-3 hit on a derived length would be the
first size Gyre explains.

## Result v335 (pre-registered code/tension_predeclared.md; code/tension.py, tension.json): PARTIAL
Target rho_Lambda = 5.25e-10 J/m^3 = 1.13e-123 rho_P.
- Route 2 (each cell counts with probability 3^-n): needs n = 227 (l_s low) / 223 (l_s high). Geometric candidates: address a
  cell on an l_s patch 57-65, in 3D 85-97, in a 4D causal diamond 116-132, cells on a proton knot 84; cells across or on a patch
  1e13-1e31. Only today's Hubble horizon (n = 256, drifts) comes within ~30. No hit.
- Route 3 (sqrt(N) trit imbalance on a horizon of radius R): l_s 1e91-1e95 too big, proton 1e83, BBN horizon 1e35,
  recombination horizon 1e9; today's Hubble radius 4x (10^0.61) - right order with nothing fitted, but it scales as H^2 and
  drifts. Exact match would need R = 2.0 c/H0 (post-hoc; not today's particle, event or de Sitter horizon).
Reading: the ledger reproduces the famous holographic coincidence rho_Lambda ~ M_P^2 H0^2 - which explains WHY dark energy is
noticeable now - only if the horizon sets it, and a horizon-set value drifts, contradicting w = -1 (v313 killed that version at
+47). With dark energy constant, its size stays an input.
