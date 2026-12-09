# v176 pre-registration: pinch-off from the skin; how much released energy goes into the bulk vs back into the boundary?
2026-12-09 00:15. Problem B1 (variant 2 of 3). User's picture: a molten, expanding gumball whose strings break into balls
(Rayleigh-Plateau pinch-off); released energy may retract into the boundary instead of heating the bulk.

## Brainstorm summary
- Constraint: post-bias energy deposited in the BULK must be <= 6% of a knot's rest energy (v175 analysis, 4.1 knots/photon).
- Past: v175 put both chain ends in the bulk, so all release went to the bulk (8.23%).
- New geometry: the knot is born at the boundary; one side of the chain stays boundary skin (a = 1.5), the other is bulk.
- Why simulate: radiation splits between the two sides, but waves with 1 < omega < 1.5 cannot enter the skin (its gap is
  a times higher) and reflect into the bulk, so the split is not simply one half.
- Disclosure: a naive half-split estimate gives ~4.1%; reflection could push it toward the full 8.2%. Not computed.

## Model
Chain of 400 grains, K/U = 20.46, ends fixed at 0 and 4 pi (720-deg knot). Skin parameters: links K, sites U a^2, a = 1.5
(v172/v175 rule). Bulk: links K, sites U. Initial state: whole chain skin, knot relaxed with centre near grain 240.
At t = 0 the right part (grains 200-399) changes from skin to bulk linearly over a pinch-off time T_p; the left part
(0-199) stays skin (the boundary). Sponges (damping 0.5) on grains 0-29 (boundary absorber) and 370-399 (bulk absorber).
Velocity Verlet dt = 0.02 to t = 400. Bulk fraction f_bulk = energy absorbed by the bulk sponge / 71.92.
Pinch-off time: Rayleigh-Plateau growth time for a one-grain thread, tau = (r / c) / 0.343 with r = 0.5 grain and
c = sqrt(K) = 4.52 grains per time: tau = 0.32 (registered case). Also reported (unscored): T_p = 0 and T_p = 5.

## Predictions (registered case T_p = 0.32)
- P1: f_bulk <= 6% -> PASS; f_bulk > 10% -> FAIL; between -> PARTIAL (as in v175).
- P2: knot stays tied (max link twist < pi) and ends in the bulk region.
