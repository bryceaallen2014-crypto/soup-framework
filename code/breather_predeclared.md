# Does a knot "breathe", and does its natural width come out near 40 grains? — pre-declared (2026-12-07)
Picture (Bryce): the medium breathes. Physics: twist fields on a grainy medium support breathers (bound, pulsing
knot-antiknot pairs) whose width is set by the lattice itself.
Model: discrete sine-Gordon chain (the standard twist-on-a-grainy-medium model): H = sum p^2/2 + (K/2)(theta_{i+1}-theta_i)^2
+ U(1 - cos theta_i), with the model's own K/U = 20.46 (U = 1). Kink length l = sqrt(K/U) = 4.52 grains.
400 grains, absorbing (damped) edges 60 grains each to remove radiation; velocity-Verlet, dt = 0.05, run to t = 6000.
Start: a twist + anti-twist (kink-antikink) pair at rest, separation d0 in {1, 2, 4} x l (three starts).
Measurements on the last 1500 time units: lump energy within +-60 grains of the centre; its oscillation; width W =
smallest window holding 90% of the time-averaged lump energy.
B1 Breather forms: in each start, a pulsing localised lump keeps >= 20% of the initial energy at the end.
B2 Natural width: W lands in 34-46 grains (the ~40 the matter amount needs, v110) in ALL three starts (i.e. the width is
   selected by the medium, not by how it started, AND has the right value).
Prediction stated now: B2 FAILS (I expect W of order 10-25 grains, and some dependence on d0).
