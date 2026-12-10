# R1: light in 3D from the gyre medium

## v231 (pre-registered, code/light3d_predeclared.md, SHA b44bb3af...; code/light3d.py): twist-only medium - PARTIAL (physics passes)
Model: a 3D medium whose energy depends only on the local twist (curl of the displacement), no compression stiffness - MacCullagh's
rotationally elastic medium (1839), the simplest mechanical form of "light is the twist of the medium". u_dot plays E, curl u plays B.
- E1 PASS: exactly two transverse modes, omega/k = c to 0.04% for k a <= 0.1 along 13 directions; polarisation transverse to 1e-16.
- E2 FAIL by the letter: the longitudinal frequency is analytically zero (D x D = 0) and came out 9e-10 c/a - the square root of
  double-precision noise (omega^2 ~ 1e-18). The registered tolerance (1e-10) was below what floating point allows. The physics (no
  propagating compression mode) is confirmed by E3.
- E3 PASS: on a 64^3 grid, a transverse pulse moves at 0.998 c along x and 0.999 c along (1,1,1); a compression pulse does not move
  (centroid shift 6e-6 of the transverse travel).
- E4 PASS (soup-specific): with grain spacing a = 2.096 l_P, the leading correction is quadratic, omega^2 = c^2 k^2 [1 - g (ka)^2/12],
  g = sum n_j^4 in [1/3, 1]. Photon speed then differs from c by (3/2)(E/E_QG2)^2 with E_QG2 = 1.65-2.86 E_Planck; LHAASO GRB 221009A
  requires > 6e-8 E_Planck (margin 2.8e7). No first-order term at all (consistent with the gyre's no-linear-LV prediction).
Disclosure: the first time-domain run had the force sign reversed (anti-restoring); fixed before E3 was judged; criteria unchanged.
Reading: a medium that resists twisting but not compressing carries exactly Maxwell light - two polarisations, one speed, no
longitudinal wave - and grain-scale structure at 2.1 Planck lengths is far below current reach. Prior art; the gyre's picture is
mechanically sound. Not shown: (1) why the medium has zero compression stiffness and is stable with it (MacCullagh/Kelvin "labile"
aether issue); (2) the same from the gyre's n-field (Ranada's construction is nonlinear); (3) charges and the value of alpha (R2, v201).
