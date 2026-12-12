# v337 sponge — HC1 follow-up: does a sponge-patterned horizon encode a flat interior? (pre-registered 11 Dec 2026)

User (23:19): maybe the boundary pattern is like a sponge. Follows v336 (scrambled bits = black hole).

## Method
N qutrits at Fibonacci points on a unit sphere; qutrit graph state on a graph with random weights in {1, 2} (mod 3). For a graph
state the entropy of a region A is exact: S(A) = rank_GF(3)(Gamma[A, not A]) x ln 3. Caps = the fN points of largest z.
N = 200, 400, 800, 1600; f = 0.1, 0.2, 0.3, 0.4, 0.5; 3 realisations (2 at N = 1600). Mean degree fixed at ~6 for every pattern.
Patterns ("sponges"), d = chord distance, d0 = mean spacing sqrt(4 pi / N):
 - SS(alpha): self-similar sponge, links at every length scale, P(link) proportional to (d/d0)^-alpha, alpha = 2, 2.5, 3, 3.5.
 - FP: fixed-pore sponge: links only for d < 3 d0, kept with the probability giving mean degree 6.
 - CP: critical-percolation sponge: 6-nearest-neighbour graph with each link kept at probability 0.35 (near threshold).
 - Control BH: dense random graph (each pair linked with probability 1/2), expected to be the black hole of v336.

## What each interior predicts (RT rule, S in units of ln 3)
 flat ball: S = N f(1-f) -> exponent beta = 1 in N at f = 0.5, parabola shape in f;
 black hole: S = N min(f, 1-f) -> beta = 1, tent shape;
 saddle (AdS): S ~ sqrt(N f(1-f)) x log N -> beta between 0.5 and 0.85, or S/sqrt(N) growing with N;
 shell (interior ends near the boundary): S ~ sqrt(N f(1-f)) -> beta <= 0.6, S/sqrt(N) flat.

## Classification of each pattern (beta from a log-log fit of mean S(f = 0.5) over N; shape fits at N = 1600, one amplitude each)
 FLAT if beta >= 0.85 and the parabola fits better than the tent by >= 2x in residual sum of squares;
 BLACK HOLE if beta >= 0.85 and the tent fits better by >= 2x;
 SADDLE if 0.6 < beta < 0.85, or beta <= 0.6 with S/sqrt(N) rising > 20% from N = 200 to 1600;
 SHELL if beta <= 0.6 and S/sqrt(N) rises <= 20%; otherwise UNCLASSIFIED.

## Verdict
 PASS if any sponge pattern (SS any alpha, FP, CP) is FLAT. Look-elsewhere noted: six sponge patterns are tried.
 FAIL if none is. Control BH must come out BLACK HOLE, else the method is invalid.
No criterion will be changed after computing.
