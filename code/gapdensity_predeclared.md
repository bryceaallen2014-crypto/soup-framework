# What gap density does the model itself give? — pre-declared (2026-12-07)
Target (v99): EM stays free for f < ~0.06 (crossover 0.07-0.09, locked by 0.10). Strong stand-in locked at all f (v96).
No rule is unique, so three rules are declared now, before computing (three tries = look-elsewhere risk, stated):
R1 Packing voids, 2D (quarks = the spaces between balls in the 2D sea, the original gap picture):
   void fraction of hexagonal circle packing = 1 - pi/(2*sqrt(3)).
R1b Packing voids, 3D (same idea, 3D close packing): 1 - pi/(3*sqrt(2)).
R2 Coupling softening: without gaps the colour sea and the hypercharge sea would be equally stiff at the reduced Planck
   scale (unification-like); gaps soften only the colour sea; in 4D a plaquette is lost if any of its 4 corners is a gap,
   so stiffness x (1-f)^4. Then (1-f)^4 = alpha3^-1 / alphaY^-1 = 51.09/56.85 (v81 targets). Also reported with SU(2):
   48.34/56.85. Caveat: v95-v99 assumed the background is shared by both seas; R2 assumes it acts on colour only.
Scoring per rule: IN WINDOW if f <= 0.06; CROSSOVER if 0.06 < f < 0.10; LOCKS EM if f >= 0.10.
Check runs (same method as v99, 2 cold + 2 annealed hot, fresh seeds) at the R1 and R2 values to confirm the verdict
directly; per-run FREE/LOCKED rule as in v99; f is free if >= 3 of 4 runs FREE.
Predictions stated now: R2 in window, R1 crossover, R1b locks EM.
