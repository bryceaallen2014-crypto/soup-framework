# Pre-declared knot test (2026-12-04, before computing)
Medium equation (static energy, standard units of Sutcliffe arXiv:0705.1468):
  E = 1/(32 pi^2 sqrt2) * integral [ (d_i n . d_i n)  +  1/2 (d_i n x d_j n).(d_i n x d_j n) ],  n = unit 3-vector field.
Reading in the framework:
  - the quartic term is Ranada's electromagnetism: F_ij = n.(d_i n x d_j n) is the field strength, its square the light energy.
  - the quadratic term is the medium's stiffness (tension).
  Derrick scaling: light alone (quartic) pushes a knot to expand; stiffness alone pulls it to shrink; together they set a size,
  the same balance as the ring model (circulation out vs tension in).
Start: standard Hopf-map ansatz with Hopf charge Q = 1, relaxed by energy minimisation on a cubic grid.
PASS criteria:
  K1 (stable knot): with both terms, the field settles to a localised configuration (energy stops falling, size stops changing).
  K2 (charge): Hopf charge stays within 0.1 of 1 throughout (no unwinding).
  K3 (energy): final E within 10% of the published Q = 1 value, E1 = 1.204 (paper says ~1% low).
  K4 (light alone cannot hold it): with the stiffness term removed, the knot spreads out (size grows, energy falls toward 0).
Grid limits (2 CPU cores) mean a coarse grid; numbers good to a few percent at best.
