# v302 pre-registration: does the shared weight Q give Einstein's curvature term (Box - R/2), as Benincasa-Dowker does?
Filed 11 Dec 2026 (00:05 CST) before computing. Last gap of the one-triangle-rule thread (v300-v301); user option 1.

## Literature (read before filing)
Aslanbeigi, Saravani & Sorkin 2014 (generalized causal set d'Alembertians, GCD): operators a phi(x) + rho sum_n (b_n/n!) Int e^{-xi} xi^n
phi(y). D = 4 conditions (as given in Belenchia 2015, arXiv 1510.04665): (i) sum (b_n/n!) Gamma(n + (k+1)/2) = 0, k = 0, 1, 2;
(ii) a + 3 sum b_n psi(n+1) = 0 (fixes the local term a); (iii) sum (b_n/n!) Gamma(n+3/2) psi(n+3/2) = -(4/3) sqrt(pi/6) (Box
normalization). Belenchia 2015: every member gives Box - R/2 in curved spacetime (the -1/2 is universal); an overall rescaling lambda of a
member gives lambda (Box - R/2).
Map: c_n = b_n / n! (Gyre's polynomial coefficients); v300's proxy G = sum c_n Gamma'(n + 3/2) = the left side of (iii).
## Criteria (computed in code/qcurv.py, 40 digits)
- C1: Q satisfies (i) (|value| < 1e-30). Expectation: PASS (v300 U3).
- C2: the rescaling lambda = RHS(iii) / G_Q is POSITIVE (same orientation as BD, whose lambda = 4/sqrt 6 = 1.633 must be reproduced as a
  check). Expectation: PASS (G_Q and G_BD both negative in v300).
- C3: a from (ii) exists (always; reported).
- Verdict: if C1 and C2 pass, Q (rescaled by lambda > 0) is a GCD member, so by Belenchia's universality its gravity term is
  Box - R/2 with BD's sign - Einstein-Hilbert from B(1) = -R/2. Then ONE weight gives Maxwell light (v301) and Einstein gravity at toy
  level. Recorded limits: universality proof's assumptions (field support below curvature radius, sprinkling average, local limit);
  the light and gravity couplings stay separate; adoption still needs a failable prediction (moratorium).
