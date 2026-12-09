# Pre-declared binding test (2026-12-04, before computing)
Background: the gauged throat solved earlier (hedgehog n = r_hat, gauge field A^a_i = eps_aij x_j (1-K(r))/r^2), units g v = 1.
Ripple: isospin-1/2 field chi (a quantum of the medium's own two-component field z) with
   H chi = [ -D^2 + mu^2 + lam (tau . n) ] chi,  D = covariant derivative (lattice links), mu = 1.
Vacuum reference: same box and grid, no throat (n = z_hat, A = 0). Its lowest level = the free threshold (box-shifted).
B1 Binding: for lam in {0.3, 0.6, 0.9}, the throat run has at least one level below the vacuum threshold by more than
   2% of mu^2 (box and grid errors cancel between the two runs).  PASS if yes for every lam.
B2 Spin 1/2: the lowest bound level is exactly 2-fold degenerate (j = 1/2) and the vacuum lowest level is 1-fold
   (spin 0).  PASS if the bound level's two lowest eigenvalues agree to < 1e-6 relative and the third differs by > 1e-3.
B3 Binding energy reported for the mass budget (not scored).
