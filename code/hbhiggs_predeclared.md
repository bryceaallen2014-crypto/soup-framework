# v319 pre-registration: HB1 kill test 4 - can counting the ledger give the Higgs's size (v / M_Planck) without tuning?
Filed 11 Dec 2026 (16:22 CST) before computing. User option 2 after v318. STRICT BAR against numerology.

## Targets
v = 246.22 GeV. Two Planck conventions (both count as tries): v / M_P = 2.017e-17 (M_P = 1.2209e19 GeV) and v / M_Pred = 1.011e-16
(reduced, 2.435e18 GeV).
## The only large number the ledger has: how many cells sit on our horizon
Two counts (both count as tries): N_A = A_H / l_P^2 and N_3 = A_H / (4 ln 3 l_P^2) (trits), A_H = 4 pi (c/H0)^2, H0 = 67.7.
## Candidate family, fixed now (code/hbhiggs.py enumerates it)
v / M = N^(-p), p = m/n with 1 <= m < n <= 16 in lowest terms (simple rationals below 1). 2 x 2 x |p set| tries in all.
## Criteria
- H1 (hit): some try matches within 5% (|log10 ratio| <= 0.0212). Reported with the look-elsewhere chance: the probability that a random
  target in the same log range is hit by the same set at that tolerance.
- H2 (physics, decisive for any hit): N grows as 1/H^2, so v = M N^(-p) would change with cosmic time as H^(2p). At nucleosynthesis
  H was ~1e20 x today's (T ~ 1 MeV); BBN allows the Higgs vev to differ from today's by at most ~ +-10% (conservative). A hit passes H2
  only if |2p log10(H_BBN/H0)| < log10(1.1). Expectation: every p in the set fails H2 (2p x 20 >> 0.04).
- Verdict: PASS only if some try passes H1 AND H2 AND its look-elsewhere chance < 1%. Expectation: FAIL - no counting rule; even a hit
  would make the Higgs vev drift with cosmic time.
## Recorded limits
Only the horizon count is tried (Gyre has no other large ledger number); other forms (exponentials of ledger numbers, logs) not tried
- adding them only raises the look-elsewhere penalty.
