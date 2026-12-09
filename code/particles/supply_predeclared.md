# Snowflake-style supply cap on the twist - pre-declared (2026-12-06)
Attractor (dilation.json insight): at T* the patch size and field obey B^2 L = h (conserved), L ∝ h^(1/3), B ∝ h^(1/3).
Baseline (saturated, r_B = 0.1, peak mode, full cascade): L T* = 2.12e12, B/T*^2 = 0.018 (yield.json, baryo2.json).
Yield (arXiv:2504.07937): strong (B >= 5e-4 T*^2): eta = 0.6/(L T*); weak: eta = 3e6 (B/T*^2)^2 / (L T*).
S1 General ceiling: scan h downward from baseline; eta_max over all h. PASS if eta_max >= eta_obs/3 (a cap COULD work).
S2 Supply cap (fixed before computing): twist dial energy rho_theta = 1/2 f^2 (2 pi H)^2 with f = V^(1/4) (phase stiffness ~ the tying energy
   scale), H = 0.258 GeV, V^(1/4) = 1.04e9 GeV. Field energy fraction r_B <= rho_theta / V; h ∝ r_B. Report eta at that cap.
   PASS if within a factor 3 of observed.
