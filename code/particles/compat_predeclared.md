# Compatibility of a three-colour (SU(3) flag-manifold) medium with existing results - pre-declared (2026-12-07)
R1 Dark-matter knot protection. Old knots: maps R^3 -> S^2 with Hopf charge in pi3(S^2) = Z. New medium target F2 = SU(3)/U(1)^2,
   pi3(F2) = pi3(SU(3)) = Z (T^2 fibre has pi2 = pi3 = 0). If the slice S^2 = SU(2)/U(1) sits inside via SU(2) in SU(3), the induced
   map pi3(S^2) -> pi3(F2) is the map pi3(SU(2)) -> pi3(SU(3)), claimed to be an isomorphism.
   Numerical check: winding number (1/24 pi^2) ∫ tr (g^-1 dg)^3 of g(x) = diag(U(x), 1), U: S^3 -> SU(2) the degree-1 identity map.
   PASS if the winding number = 1 to grid accuracy (|w - 1| < 0.02). (Product-medium alternative S^2 x F2: protection is trivial.)
R2 Bits per ball. Colour has three values (Z3 triality). PASS if colour can be carried by patterns of 2-state balls (ceil(log2 3) = 2 bits
   per colour label) without changing the bit density (1/G = 4 eta) or the 4 pi budget (both are counts of boundary bits, not of
   bulk field components).
R3 Bonus check (registered): theta = 2pi/3 is the SU(3) centre element; Standard-Model charges obey Q = triality/3 mod 1, so the
   one-third turn used for quark charges is the colour medium's built-in three-fold rotation.
