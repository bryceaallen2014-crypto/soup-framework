# v173 pre-registration: soup gravity as two linear fields; knots source both equally (2026-12-08 23:15)

**Problem:** SG1 (gravity thread item 1-3). **Connections:** C11.

## Brainstorm summary (METHOD.md step 1b)
- Constraints: masses add; Newton; light bending (gamma = 1) and Mercury (beta = 1); Schwarzschild second-order factor
  (clock^2 x space-stretch = (1 - x^2)^2 in isotropic form, 0.986 at 3 r_s); equivalence principle (MICROSCOPE ~1e-15).
- Past failures: one-function exponential metric (ringdown, missing ingredient); radial outflow (mass non-additive, wrong mechanism).
- Literature: static isotropic Schwarzschild = two harmonic functions A = 1 + x, B = 1 - x (x = GM / 2c^2 r) with
  space factor A^4 and clock rate B/A (conformally flat form; Brill-Lindquist superposition for A).
- Rule proposed: the medium carries two linear fields A (compression) and B (tension), each a sum of 1/r terms from
  knots; ruler length w = sqrt(K/U) ~ A^-2; clock omega0 = sqrt(U/I) ~ B/A; hence light speed ~ B/A^3.
  Interpretation (user's magnet balance): a knot's clock is the balance of tension against compression.
- Honest status of the rule: reverse-engineered to match GR's single-body field (it is the isotropic Schwarzschild
  structure in soup language). Its soup-native content is the claim that a static knot sources A and B EQUALLY, which
  requires zero net internal stress (gradient energy = potential energy; Derrick/virial theorem for kinks).
- Why compute: the zero-stress property of the soup's own discrete knot (finite chain, fixed ends) is not guaranteed.
- Pre-mortem: if V1 fails, static knots would source clock and ruler fields unequally, violating the equivalence
  principle in this rule; the rule would need a different source assignment.

## Variant count: this is variant 1 of budget 3 for the two-field rule.

## Predictions
- G1 (analytic, reproduces known physics; scored for completeness): with A, B as above,
  clock rate = 1 - 2x + ..., index n = 1 + 4x + ... (gamma = 1), g_tt = 1 - 4x + 8x^2 (beta = 1), product factor
  (1 - x^2)^2 = 0.9862 at r = 3 r_s (x = 1/12), horizon (clock stops) at x = 1, masses add (A, B linear).
- V1 (computed): relaxed 720-deg knot in the discrete chain E = sum[(K/a)(1 - cos dtheta) + U a (1 - cos theta)],
  K/U = 20.46, 200 grains, a = 1, ends 0 and 4 pi: |E_grad - E_pot| / E_total < 1%.
- V2 (computed): same with uniform stretch a = 1.5 (grain density changed): |E_grad - E_pot| / E_total < 1%.
- Verdict: PASS if G1, V1 and V2 all hold.
