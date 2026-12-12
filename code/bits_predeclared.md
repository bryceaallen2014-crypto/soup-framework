# v336 bits — HC1: are Gyre's grains the inside view of a three-state code? (pre-registered 11 Dec 2026, before computing)

Design: problems/HC1_bits_to_grains.md.

## B1 scrambled sphere (exact numerics)
N = 12 qutrits at Fibonacci points on a sphere, Haar-random pure state (5 realisations). Caps = the k points of largest z,
k = 1..11, cap area fraction f = k/N. Entropy S(k) of each cap (natural log). Two interior readings via the RT rule
(S = area of the minimal interior surface ending on the cap edge, in bit units):
 - flat ball: minimal surface = flat disk, S proportional to 4 f (1 - f) (sin^2 of the cap angle);
 - black hole (interior filled by a thermal blob): S = min(k, N - k) ln 3 (Page tent, small correction near half).
Fit each shape with one free amplitude to the mean S(k); compare residual sum of squares.
 PASS ("scrambled bits make flat space") if the flat shape fits better by a factor >= 2; FAIL ("scrambled bits make a black
 hole") if the tent fits better by >= 2; otherwise INCONCLUSIVE.

## B2 isotropy (min-cut on graphs; RT for random qutrit tensor networks = min-cut x ln 3)
Ball radius R = 10 (mean spacing 1). Graphs: (P) Poisson points, density 1, symmetrised 6-nearest-neighbour edges, 3 realisations;
(L) cubic lattice points in the ball, 6 neighbours (control). Boundary shell r > R - 1. For 24 random unit directions n, source =
shell nodes with n.x > 0, sink = shell nodes with n.x < 0; unit capacity per edge; min-cut via max-flow. Anisotropy = max/min of
the (realisation-averaged) min-cut over directions.
 PASS if Poisson anisotropy <= 1.15 AND lattice anisotropy >= 1.25 (random wiring is what makes area direction-blind).
 FAIL if Poisson > 1.15 (random wiring not isotropic) or lattice < 1.25 (no difference: randomness not needed).

## B3 area law in the grain code
Poisson graph as in B2; source = nodes with |x| < r, r = 2, 3, 4, 5, 6; sink = shell. Fit min-cut = c r^p.
 PASS if 1.8 <= p <= 2.2 (bulk information capped by area); FAIL otherwise (e.g. p ~ 3, volume law).

## Overall
HC1 "bits alone make space" is supported only if B1 PASSES. "Grains are the code's random wiring" is supported if B2 and B3
PASS. No criterion will be changed after computing.
