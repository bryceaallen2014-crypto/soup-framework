# Can a linked dark-matter knot release the field? - pre-declared (2026-12-06)
In the Faddeev-Skyrme / Ranada medium, field lines are preimage curves of n; linking (Hopf/helicity) can change only through a point
where n is singular (a hedgehog defect). Barrier = energy of the hedgehog core, cut off at the bit scale a (the medium's lattice).
Hedgehog n = rhat: e2 = 2/r^2, e4 = 1/r^4 -> E_b(a) = NORM * 4 pi * [2(R-a) + (1/a - 1/R)], NORM = 1/(32 pi^2 sqrt2), knot units (E_knot = 1.204).
U1 Numerical check: the hedgehog energy on our grid (N=64, L=4, h = 0.127) matches the analytic formula within 10%.
U2 Soup scale: knot length unit l0 = hbar c / m (m = 132 TeV), a = 2 l_P (bit spacing). Release needs thermal unlinking at T_rel ~ m/3:
   rate ~ T exp(-E_b/T) > H(T_rel).  PASS if E_b/T_rel < ln(T_rel/H) (~ 33).
Expected: FAIL (topological pinning is effectively permanent), which would mean the m/3 release in dmrelease.json lacks a mechanism.
