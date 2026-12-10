# v235 amendment (2026-12-09 23:50), filed before any criterion was judged on a valid mesh
Problem found in the first run (2000 interior points): random points placed exactly on the cube faces made 3956 of 21707 Delaunay
tetrahedra flat (zero volume); the volume cut removed them, leaving holes. The mesh was not closed (monopole sum -8, spectrum errors up to
19%), so that run is INVALID and is not scored. Change of setup: a periodic unit box (3-torus) meshed by periodic Delaunay (27 images, keep
tets whose centroid lies in [0,1)^3, vertices identified mod N). No walls, no flat tets, closed mesh. Exact continuum spectrum:
omega = 2 pi |n|, real-mode multiplicities 12 at |n|^2 = 1, 24 at 2, 16 at 3 (two polarisations x wavevectors); plus 3 + (N-1) zero modes
(uniform fields and gradients).
Criteria translated (same intent): G1 unchanged. G2 at ~8000 points: lowest physical modes form clusters of sizes 12 and 24 (and 16 if
resolved) with cluster-mean omega within 5% of 2 pi x (1, sqrt2, sqrt3). G3 unchanged (largest relative error of the 12+24 lowest modes
shrinks from 2000 to 8000 points). G4: integers to 1e-9 and they sum to exactly 0 over the closed torus mesh.
