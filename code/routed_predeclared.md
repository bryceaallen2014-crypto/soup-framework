# v341 routed — HC1 repair: route the horizon's links through interior grains instead of directly across the sphere

Pre-registered 12 Dec 2026 (00:10), before computing. Follows v338-v340 (direct long links leak ~1% sharing below the switch-on).

## Honest scope (stated in advance)
The grains are sprinkled uniformly in a ball, so flatness of the interior is an INPUT here. This test does not show that bits create
flat space. It tests whether routing through a random, finite grain network repairs the long-range problem: zero sharing between
small opposite patches, a sharp switch-on at the flat-ball point, flat sharing above it.

## Method
Poisson grains (density 1) in a ball of radius R = 8, 10, 12 (2 realisations each); symmetrised 6-nearest-neighbour links (as v336).
Boundary = grains with r > R - 1. Random-tensor-network rule: a boundary region's information = min-cut (unit capacities) between
that region's boundary grains and all other boundary grains, interior grains free (max-flow). Caps by solid angle: fraction f of the
boundary shell with largest z (A) and smallest z (B). I(f) = S(A) + S(B) - S(A u B). Normalised by S_half (cap f = 1/2).
Flat-ball prediction (code/flat_twocap.py), no free parameter: I/S_half = flatI(f) / 0.25 -> 0 below f 0.267, 0.70 at f 0.35,
1.14 at 0.40, 1.58 at 0.45.

## Criteria (R = 12)
- W1 (no early sharing): I(0.15)/S_half <= 0.02 (v338's direct sponge: 0.038).
- W2 (flat above switch-on): I(0.40)/S_half within 20% of 1.14 and I(0.35)/S_half within 30% of 0.70.
- W3 (switch location): the first f with I/S_half > 0.05 lies in 0.25-0.30.
- PASS if W1, W2, W3. Reported: R = 8, 10 trends; boundary grain counts.
No criterion will be changed after computing.
