# Reconciling the gap assumptions (v95-v100) — pre-declared (2026-12-07)
Problem: v95-v99 assumed one gap background shared fully by colour and EM seas; v100 R2 assumed gaps soften colour only.
If shared equally, gaps shift both stiffnesses by the same factor and cannot explain the coupling gap at all.
Declared options, computed after this file is hashed:
C1 Colour-only gaps (EM sensitivity s = 0). f = 2.6% (v100). EM is then untouched (free by construction); the colour sea
   locks (v95 Z3 from 2%; v96 SU(2) always). Consistent, but needs a reason the EM sea doesn't feel the gaps.
C2 Charge-weighted sharing: a sea feels quark-gaps in proportion to how strongly quarks charge it, using the same weights
   that set how quarks screen each coupling (vacuum polarisation): s = (sum over one generation's quark Weyl fields of Y^2,
   k_Y = 1) / (sum of colour index T = 1/2 per triplet) = (11/6) / 2 = 11/12.
   Solve ((1-f)/(1-s f))^4 = 51.09/56.85 for f; EM-sea effective density = s*f; compare to the v99 window (< 0.06 free).
   Predicted: FAIL (s close to 1 forces a large f that locks EM).
C3 Normalisation check: R2 used k_Y = 1 (v81 "natural"). With the GUT normalisation k_Y = 5/3, alpha1^-1 = 0.6*56.85
   = 34.11 < 51.09, so the colour sea would be the STIFFER one and R2 has no positive solution. Reported as a stated
   dependence of R2 on the normalisation choice.
Score: C1 consistent (yes/no); C2 PASS if s*f < 0.06; C3 reported.
