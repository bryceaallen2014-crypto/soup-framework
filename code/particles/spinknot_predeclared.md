# 2++ glueball as the spinning charge-1 knot - pre-declared (2026-12-07)
Rigid-rotor quantisation of the relaxed charge-1 knot (knot_f64_field.npy; flag-medium stable, glueball.json).
Static: E = kappa2 * l * ∫[|dn|^2 + sum_{i<j}(n.(d_i n x d_j n))^2] d^3x~ ; ∫ = E_code/NORM = 1.204 x 32 pi^2 sqrt2 = 537.8.
Rotation about a transverse axis (x): dn/dt = omega L n, L = y d_z - z d_y. Kinetic term (Faddeev-Skyrme Lagrangian):
 I = 2 kappa2 l^3 I~,  I~ = ∫[ |L n|^2 + sum_i (n.(L n x d_i n))^2 ] d^3x~ (computed on the saved field; also about y, and z for reference).
Spin-2 level: m(2++) = M0 + 3 hbar^2 / I. Ratio = 1 + 3 eta^2 / (537.8 * 2 I~) with eta = hbar c / (kappa2 l^2) = hbar c * 537.8 / (M0 l).
Fixed inputs: M0 = 1.73 GeV (0++), l = 0.175 fm (lattice flux-tube field reach, arXiv:1404.1172), hbar c = 0.1973 GeV fm.
S1 PASS if the ratio is within 10% of 1.39 (1.25-1.53) AND the spin energy is < M0 (semiclassical regime).
Reported, not scored: l = 0.983 fm (healing length).
