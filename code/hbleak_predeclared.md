# v306 pre-registration: HB1 kill test 1 - does a honeycomb of inward boundary sources leak its directions into bulk waves?
Filed 11 Dec 2026 (00:58 CST) before computing. User: "lets proceed to try to extend it to all fields" (problems/HB1_fields_from_ledger.md).

## Method (code/hbleak.py)
Unit sphere; ledger cells = honeycomb vertices = centroids of an icosahedral geodesic triangulation (frequency f: 20 f^2 cells),
each weighted by its spherical-triangle area; cell size a = sqrt(4 pi / N). A scalar wave (the Higgs as the simplest field) inside is
rebuilt from the cells by the discrete Kirchhoff-Helmholtz integral phi(x) = sum_i w_i [G d_n phi - phi d_n G](x, y_i),
G = e^{ik|x-y|}/(4 pi |x-y|), with the cells holding a plane wave's values. For 200 directions n, phi is rebuilt on the chord
x = t n, |t| <= 0.5; the unwrapped phase's slope gives k_eff(n). Anisotropy A = (max - min) k_eff / k; mean shift D = <k_eff>/k - 1.
## Criteria
- K0 (check): at the finest grid (f = 64) and kR = 10 the rebuilt wave matches the exact one to < 1e-3 (amplitude, on the chord).
- K1 (no first-order leak): fit A against ka over f = 8, 16, 32, 64 at kR = 10; slope p >= 1.9 (leading leak at least quadratic in
  ka). Expectation: PASS (centroid quadrature is second order; icosahedral symmetry may push it higher).
- K2 (coefficient stable in size): at fixed ka ~ 0.25, A changes by < 10x between kR = 5, 10, 20 (so extrapolating to a horizon-sized
  ledger is not wild). Expectation: PASS.
- K3 (observation): with a = 2.096 l_P (ledger spacing, C22) and A = c2 (ka)^2, the photon/Higgs anisotropy scale
  E_A = (hbar c / a) / sqrt(c2) must exceed 1.3e11 GeV (Fermi GRB 090510 bound on quadratic Lorentz violation). Expectation: PASS easily.
- Verdict: PASS of K1-K3 means the old model's lattice problem (v193) disappears once each bulk point is rebuilt from a WIDE patch
  (here, the whole sphere), and HB1 survives kill test 1.
## Recorded limits
Scalar field only; continuous cell amplitudes (three-state amplitudes are kill test 2); static frequency-domain waves; small systems
(kR <= 20) extrapolated to horizon size; the cells' honeycomb is the dual of the geodesic grid (12 pentagons, unavoidable on a sphere).
