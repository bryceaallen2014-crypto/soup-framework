# v294 pre-registration: the six-contact sky pattern of a honeycomb-cell bubble (user image, rings with six contact points)
Filed 10 Dec 2026 (22:25 CST) before computing. Option 1 after v293 and the ring detail (snowglobe.md).

## Geometry (fixed now)
Our bubble interior = open FRW, spatial slices H^3 (curvature radius 1). Six grazing collisions with neighbours lying in one plane
(the 2D sheet), 60 deg apart: each leaves a collision boundary modelled as a totally geodesic plane at distance delta from the bubble
centre, normal along its neighbour's direction (hyperboloid model: plane x.n = 0, n = (sinh delta, cosh delta u); distance from a point
x: sinh d = |x.n|). An observer sees that collision as a disc iff d < chi_ls, the comoving last-scattering distance in curvature units:
chi_ls = sqrt(Omega_k) x D_ls/(c/H0), D_ls/(c/H0) = 3.15 (flat LCDM, h 0.68): chi_ls = 0.134 (Omega_k 0.0018), 0.070 (0.0005).
delta scanned 0.02-1.0 (not fixed by anything - stated).

## Criteria
- S1 (central observer): number of visible discs and their angular radii; the pattern is the "ring of six" (centres on one great circle,
  60 deg apart) iff delta < chi_ls. Reported.
- S2 (typical observer): observers uniform in hyperbolic volume within radius R = 1, 2, 3 of the centre (measure stated; infinite
  interior means R -> infinity). Report P(k discs) for k = 0..6 and P(>= 3). DISTINCTIVE only if P(>= 3 | >= 1) > 0.1 for some
  delta with P(>= 1) not negligible. Expectation: NOT distinctive - seeing several requires sitting near the centre (P ~ (chi_ls/R)^3).
- S3 (multipoles, exact symmetry argument stated now): six-fold symmetry about the plane's normal allows only m = 0 mod 6, so l = 2, 3
  are purely m = 0 (axial). The observed quadrupole/octopole planarity (power in |m| = l) is therefore NOT produced. Numeric check with
  six equal cap discs: fraction of l = 2, 3 power in m = 0 must be > 0.99; l = 6 must show m = +-6. Expectation: confirmed.
- S4 (data): a central observer with six DETECTABLE discs exceeds WMAP's N < 4.0 (95%) -> such amplitudes excluded for central
  observers; undetectable amplitudes unconstrained (amplitude not modelled).
## Verdict rule
"Six discs on a great circle" counts as a distinctive Gyre prediction only if S2 is distinctive. Otherwise record: visible only to
near-central observers; typical observers see 0-1 discs; no planar-anomaly link (S3).
