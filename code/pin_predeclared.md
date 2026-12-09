# v169 pre-registration: two-lattice pinning (frog-levitation picture) - does the strand lock at the two spacings?
Strand of N=80 grains (free ends), springs k = K = 20.46 with natural length l0; two substrates of equal soup strength A = U = 1:
 V = -A cos(2 pi x) (code layer, period 1) - A cos(2 pi x / p) (diamond zigzag, p = sqrt(2/3)).
For each l0 in 41 values on [0.70, 1.15]: global-ish minimum from 24 starts (uniform spacings 0.70..1.15 x random offsets,
L-BFGS), keep lowest energy; record mean spacing s = (x_N - x_1)/(N-1).
"Locked" at target t if |s - t| <= 0.01.
P1: locked at t = 1.0 for >= 10% of the l0 values.
P2: locked at t = sqrt(2/3) = 0.8165 for >= 10% of the l0 values.
P3 (smooth alternative excluded): fraction of l0 values with |s - l0| <= 0.01 (unlocked, follows its own length) <= 60%.
PASS = P1-P3. Not run before hashing.
