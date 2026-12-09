# v175 pre-registration: release splash when a knot leaves the stretched skin (B1 independent check), 2026-12-08 23:58

**Problem:** B1 (balloon-skin boundary). Brainstorm: problems/B1_brainstorm.md (committed before this file).
Variant 1 of 3 for B1.

## Model (v166 method with the v172 skin scaling)
Chain of v113/v166 (K/U = 20.46, 200 grains, ends 0 and 4 pi = 720-deg knot). Skin at stretch a = 1.5: v172 rule
E = a E_1D(a) -> links K, sites U a^2 (knot width w/a). Static relaxed knot in the skin, then parameters switched to the bulk
(links K, sites U) at t = 0 with theta_dot = 0. Velocity Verlet dt = 0.02, sponge damping 0.5 on the outer 30 grains,
run to t = 300. Splash = energy absorbed by the sponge; fraction f = splash / (relaxed bulk knot energy 71.92).

## Disclosure (made while setting up, before any dynamics was run)
The brainstorm's 48.7% was the energy difference between environments, much of which returns to the medium rather than
radiating. The v166 rule (radiated = bulk energy of the skin profile minus the relaxed bulk knot) with the continuum
Derrick formula E(lambda) = E0 (lambda + 1/lambda)/2, lambda = 1.5, estimates f ~ 8.3%: inside the undecided band.
The same formula reproduces v166 (lambda = 1.2247 -> 2.06% vs 1.9% measured). Thresholds below are unchanged from the
brainstorm committed earlier.

## Predictions (thresholds fixed in problems/B1_brainstorm.md)
- S1: f <= 6% -> PASS (skin picture survives at 4.1 and 2.47 knots per photon).
- f > 10% -> FAIL (dilution kills the skin picture's matter result).
- 6% < f <= 9.7% -> PARTIAL: survives only at the v115 count (2.47 knots per photon), fails at the Kibble-Zurek count (4.1).
- S2 (consistency): energy absorbed equals the static release estimate (bulk energy of skin profile minus relaxed) within 15%.
- S3: no unwinding (max link twist < pi).
