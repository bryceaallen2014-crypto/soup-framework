# EM at its real stiffness: does a gap background still lock it? — pre-declared (2026-12-07)
Follows v96 (EM tested only at a fragile stiffness, 1.1). Real EM stiffness at the reduced Planck scale:
beta = alpha_em^-1 / (4 pi) = 105.19 / (4 pi) = 8.37 (v81 target). Use beta = 8.37.
Sea: 4D compact U(1), 8^4, same gap rule, gap densities f in {0, 0.02, 0.05, 0.10, 0.20, 0.30} (same seed as v96).
Each f run from BOTH a cold and a hot start (to catch metastability); Metropolis, delta 0.5, 3 hits.
Diagnostic fixed by the v96 lesson: lock strength = Creutz chi(3,3) (distance 3); EM "free" if chi(3,3) <= 0.02 in both
starts (the SU(2) strong stand-in had chi(3,3) = 0.23 with no gaps and more with gaps, v96 post-hoc).
E1 EM free at f = 0.02 (the density that locked the Z3 strong sea everywhere, v95).
E2 EM free at every f <= 0.10.
E3 Report the lowest f (if any) where EM locks (chi(3,3) > 0.02 in either start).
Combined with v96 (strong stand-in locked at every f), E1 passing means a window exists where a shared gap background
locks the strong sea but leaves EM free, with the split coming from kind + real stiffness.
