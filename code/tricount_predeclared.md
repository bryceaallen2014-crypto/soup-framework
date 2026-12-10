# v242 pre-registration: the derived triangle weight on INTEGER COUNTS, on actual sprinklings
Filed 10 Dec 2026 before any code was run.

## Weight on counts
For a causal triangle x < y < z let n' = (number of events strictly between x and z) - 1 (the middle event y excluded). Then
  g(n') = (1-eps)^{n'} * sum_k c_k (eps/(1-eps))^k n'(n'-1)...(n'-k+1),  (c0..c3) = (1, -9/5, 7/10, -1/15)
has Poisson mean e^{-xi} P*(xi), xi = eps V(x,z) (falling-factorial identity, as Benincasa-Dowker's f(n)). eps = 0.1.
Action at z: S = sum over triangles g(n') Phi^2 / 2, Phi = (1/2) F_mn u^m w^n, unit constant E (F_03) or B (F_12).

## Criteria
- I1 (inversion): sum_n Pois(n; V) g(n) equals e^{-eps V} P*(eps V) to 1e-12 relative for V = 0.5, 5, 20, 50 (numerical check).
- I2 (sprinklings reproduce the exact mean): Poisson sprinklings (density 1) of the past cone of z, depth T = 8, 2000 sprinklings;
  the sample means of S_E and S_B agree with the exact sharp-cut 1D mean (same T) within 3 standard errors.
- I3 (a finite region reaches Maxwell): the exact sharp-cut mean S(T) for T = 8, 12, 16, 24 approaches the damped limit
  S_E -> -10/pi, S_B -> +10/pi: within 5% at T = 24, and S_E/S_B within 5% of -1 at T = 24.
Reported, not graded: per-sprinkling standard deviation of S_E and S_B relative to 10/pi at T = 8.

## Recorded limits
Constant field; small-angle action; flat spacetime; single nonlocality eps; T = 8 is the only sprinkled depth.
