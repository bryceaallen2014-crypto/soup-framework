# v340 sharpen — does the sponge's switch-on sharpen with more bits per site (bond dimension), as the v339 reading predicts?

Pre-registered 12 Dec 2026 (00:00), before computing.
Sponge SS_2 as in v337-v339 (sites at Fibonacci points, link P ~ (d/d0)^-2, mean degree 6). Each site carries m qutrits; each
linked site pair gets an independent uniformly random m x m block over GF(3) between their qutrits (a link carries up to m qutrits:
bond dimension 3^m). No links inside a site. (Independent copies per qutrit would only multiply entropies by m - no shape change -
so they are not used.) Exact GF(3) ranks; caps and opposite-cap mutual information as v338, per qutrit (divide by mN).
Runs: (m, N) = (1, 800), (2, 800), (3, 800) [3 realisations each], (1, 1600), (2, 1600) [2 each]. f = 0.1, 0.15, 0.2, 0.25, 0.3,
0.35, 0.4, 0.45 for I; single caps f = 0.1-0.5 for the amplitude k_m (S = k_m mN f(1-f)).
Flat-ball reference (code/flat_twocap.py): switch-on f 0.267; I/(mN) = k_m x 0.292 at f 0.40.

## Criteria (N = 800)
- S1 (sharpening): I(0.15)/(mN) at m = 3 <= 0.5 x its value at m = 1.
- S2 (flat preserved): I(0.4)/(mN) at m = 3 within a factor 1.5 of k_3 x 0.292, and closer to it than to the black hole k_3 x 0.6.
- PASS if S1 and S2: the smoothing is a small-bond-dimension effect and the sponge's flat interior sharpens toward the flat ball.
- FAIL if S1 fails (smoothing built into the sponge) or S2 fails (more bits per site spoil flatness).
- Reported: the same quantities at N = 1600 for m = 1, 2 (does it hold at finer sampling?); the onset curve for every m.
No criterion will be changed after computing.
