# v338 twocap — decisive check of v337: do two opposite caps of the sponge horizon share information like a flat interior?

Pre-registered 11 Dec 2026, before computing. Pattern: v337's self-similar sponge SS_2 (links P ~ (d/d0)^-2, mean degree 6, qutrit
graph state, exact GF(3) ranks). A = the fN points of largest z, B = the fN points of smallest z (opposite caps).
Mutual information I(f) = S(A) + S(B) - S(A u B) (units of ln 3).
N = 800, 1600 (3 realisations), 3200 (2 realisations); f = 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45.

## Flat-ball prediction (RT, computed in advance, code/flat_twocap.py; S = N x area / 4 pi)
I = 0 until the connecting tube (catenoid between the two cap circles) beats two disks: switch-on at f = 0.267.
I/N = 0.066 (f 0.30), 0.174 (0.35), 0.285 (0.40), 0.396 (0.45). Black hole (tent): I/N = max(0, 4f - 1): 0.6 at f = 0.4.
Both scaled by the sponge's own single-cap amplitude k (fit S_cap = k N f(1-f) at the same N).

## Criteria
- M1 (no sharing before the switch): at N = 3200, I(0.15)/N <= 0.1 x k x 0.285; AND I(0.15)/N falls by >= 30% from N = 800 to
  N = 3200 (sharing below threshold must die away as the sphere gets finer).
- M2 (after the switch, flat not black hole): at N = 3200, I(0.4) within a factor 1.5 of k x 0.285 N, and closer to it than to
  the black-hole k x 0.6 N.
- PASS = M1 and M2 (flat interior survives the two-cap test). FAIL otherwise.
- L1 (reported separately): local exponent of S(half cap) from N = 1600 to 3200; PASS if >= 0.9.
No criterion will be changed after computing.
