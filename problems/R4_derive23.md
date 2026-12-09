# v183: deriving the 2/3 weight (R4 fix 1), paper result
Pre-registered: code/r4_derive23_predeclared.md (SHA-256 2a711ad7...).

## Derivation
- Screen bits: N_2D = (R/a)^2 (1 nat per grain on the eternal horizon).
- Counting rule (new): bulk cells that can be told apart <= screen bits. Cells of size L: N_3D = (R/L)^3.
- Saturate the bound: (R/L)^3 = (R/a)^2, so L^3 = a^2 R. The 2/3 is the 2D/3D dimension ratio.
- Knots = smallest stable distinguishable cell, giving L/a = (R/a)^(1/3) = 1.7e20.

## Tests
- T1 PASS (weak): one new counting rule, no fitted number. An order-one prefactor and the choice of which particle defines L are not fixed (3.3 decades of slack).
- T2 PASS: failable predictions written:
  (a) The universe must end in a lasting accelerating (de Sitter-like) state with a finite final horizon. If dark energy decays and acceleration stops, there is no final horizon and the rule loses its screen: FAIL.
  (b) Inverting it, particle sizes predict the final horizon: R/a = (L/a)^3 = 10^56.4 (proton) to 10^66.3 (electron); actual 10^60.7. Passes, but only to +-5 decades.
  (c) If the cells are also spacetime's resolution limit, distant quasars blur (Ng holographic foam). Perlman et al. 2016 say X-ray/gamma data rule this out if the fluctuations accumulate; Ng & Perlman 2022 argue the phase effects may not add up. Contested. The soup can avoid this by saying the cells are matter cells, not geometry jitter. That is a choice to record, not a free pass.
- T3 known pass (not evidence).
- T4 PUBLISHED: this is the Ng-van Dam holographic spacetime foam counting (1994; alpha = 2/3). Recorded as connection C15.

## Effect on the dark-energy conflict (candidate 4 kill test 1)
The final horizon is one number for all time. It is set by the whole future, so it does not drift even if dark energy evolves. The earlier "1% change -> 0.3% mass shift" compared different universes, not drift within one. The drift conflict goes away if the final horizon exists. New problem: knots today would depend on the far future (teleological). Needs a causal reading, e.g. the count is fixed by the layer's total bit budget at the start.

## Verdict
PASS (weak) for the form: L^3 = a^2 R follows from 2D-to-3D bit counting with one new, published rule and no fitted number. It is not evidence for the number, which was known first. The spread between particles (proton vs electron) is still unexplained.
