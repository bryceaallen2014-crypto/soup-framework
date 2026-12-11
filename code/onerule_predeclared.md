# v300 pre-registration: "one triangle rule" - can ONE weight on the grains give both Maxwell light and Einstein gravity?
Filed 10 Dec 2026 (23:30 CST) before computing. User's image: "infinite 2D possibilities converging at 3 points"; option 1.

## Known structure (from v241's derivation, tri3_predeclared.md)
Weights W = e^{-xi} P(xi), xi = eps x (interval volume), P = sum c_k xi^k. Divergences cancel iff sum c_k Gamma(k + s) = 0 at three
consecutive half-steps. Light (triangle measure, extra tau^6): s = 2, 2.5, 3 -> P* = 1 - 9/5 xi + 7/10 xi^2 - 1/15 xi^3; finite
Maxwell part proportional to the log moment L = sum c_k Gamma'(k + 3) (from Int tau^5 K ln tau). Scalar / gravity
(Benincasa-Dowker, pair measure): s = 0.5, 1, 1.5 -> BD = 1 - 9 xi + 8 xi^2 - 4/3 xi^3 (4D); its finite d'Alembertian part,
by the same derivation, proportional to G = sum c_k Gamma'(k + 1.5) (proxy, stated as an assumption: the same Bessel-expansion logic
as v241 applied to the pair measure).
## Criteria (computed in code/onerule.py)
- U1 (structure): BD's moments vanish at s = 0.5, 1, 1.5 and P*'s at 2, 2.5, 3 (|value| < 1e-12). Expectation: PASS - same rule,
  shifted by 3/2 (the triangle's middle event).
- U2: does any CUBIC satisfy all six conditions (with P(0) = 1)? Expectation: NO (6 conditions, 3 free coefficients) - literal
  one-cubic weight FAILS.
- U3: the unique degree-6 polynomial Q (Q(0) = 1) satisfying all six. Compute G_Q and L_Q. PASS (one weight works, at this level) if
  both are nonzero and sign(G_Q) = sign(G_BD) and sign(L_Q) = sign(L_P*). Expectation: none (~50/50).
- U4 (stated now): even if U3 passes, a shared weight fixes the shape, not the couplings - light's beta and gravity's prefactor stay
  separate, so no new number (alpha-G link) follows unless the couplings are also tied. Recorded.
## Recorded limits
Proxy for gravity's finite part (log moment at s = 1.5) not derived in this repo; constant fields / flat space; realization on integer
counts assumed; curvature (R) term of BD not separately checked.
