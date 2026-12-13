# SEA-T2 hunt52 - can Sea/Gyre structural numbers give 1/alpha_s at the grain? (leak brainstorm target)

Pre-registered 13 Dec 2026 (14:52 CT), before any candidate value is computed in this session.
Disclosure: I know 16 pi = 50.27 and 17 pi = 53.41 (both outside the window). No other family value has been looked at.

## Target
1/alpha_s at the grain scale mu_g = 5.8e18 GeV, two-loop Standard Model running (v348): 52.1. Window W = [51.3, 52.9]
(+-0.8 = proton mass within a factor 2, leak_brainstorm.md; covers the alpha_s(M_Z) error, +-0.07, and two-loop/threshold
spread). Relative half-width 1.54%.

## Candidate families (fixed now; nothing added after computing)
- A (simple): k * pi^n, k = 1..20, n = 0..3. 80 values. Motivation: counts of sea states times a geometric factor.
- B (structural): 2^a 3^b pi^c 2.096^d, a, b in -3..3, c in -2..3, d in -2..2. 1470 values. 2 = the 2D sea, 3 = three
  internal directions / three states (S0a, Gyre circulant), pi = geometry, 2.096 = Gyre grain spacing in Planck lengths.

## Look-elsewhere (null)
For each family: P_chance = probability that a target drawn log-uniformly in [10, 100] lands within +-1.54% of at least one
family value (computed exactly from the union of windows, checked by 1e6-draw Monte Carlo).

## Verdict rule (per family; family A judged first)
- HIT-SIGNIFICANT: at least one value in W and P_chance < 5%.
- HIT-NOT-SIGNIFICANT: value(s) in W but P_chance >= 5% (numerology; not evidence).
- MISS: no value in W.
Even a significant hit is only "worth deriving": it becomes a Sea claim only with a derivation of WHY that combination is
1/alpha_s at the grain. No criterion will be changed after computing.
