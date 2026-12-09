# Does the field lock knots, and is there a "frozen zone" around them? — pre-declared (2026-12-07)
Picture (Bryce): electromagnetism is the tension that keeps knots from untying; the knot is held "frozen in time",
with a time dilation so local to the throat that we don't see it.

Sea: 3D diamond-lattice ice (the v80/v84 sea). Arrows on bonds; ice rule = Gauss's law (2 in / 2 out per node).
A "charged knot" = a node breaking the ice rule (3 in 1 out, charge +-1). Dynamics = ring (hexagon) flips, the same moves
that gave light in v84; the local "clock rate" of the sea = how often a ring can flip (fraction of flippable rings).
Box: periodic, 6x6x6 cubic cells (1728 nodes). Two opposite charges placed half a box apart (net charge must be zero).

## Frozen-zone test (Z) - charges held fixed, ring flips only
Z1 Zone exists: flip rate of rings touching the charge node / far-field rate (rings > 7 bond-lengths away) < 0.90.
   Expected PASS, and for a nearly trivial reason stated now: at a 3-in-1-out node only 3 of 6 bond pairs are in/out,
   versus 4 of 6 at an ice node, so the naive core ratio is 0.75.
Z2 How it fades: fit the deficit 1 - rate(r)/rate_far for rings NOT touching the charge to A*r^-p.
   "Field-energy" reading: p in [3,5] (deficit follows field strength squared, ~1/r^4).
   "Gravity-like" reading: p in [0.5,1.5] (GR clock slowdown goes as 1/r). Anything else: neither.
   I predict the field-energy reading. If the gravity-like reading wins, that is the interesting outcome.
Z3 Freezing strength: for protons the slowdown would need to be ~1e65. Score PASS only if core slowdown (1/ratio) >= 10.
   Predicted FAIL (about 1.3).

## Lock test (L) - charges allowed to hop (move by flipping one of their bonds), ring flips continue
L1 Lone charge: with its partner half a box away, survival after 200 time steps >= 0.95 over 40 runs.
L2 Neutral knot: a tight pair (created on one bond, then each makes 1 hop) annihilates ("unties") within 200 steps
   in >= 50% of 40 runs.
L3 Exact rule: no charge ever disappears except by meeting an opposite charge (count of lone vanishings = 0).
   L3 holds by construction (Gauss's law is built in); it is a check of the code, not evidence.
One time step = one hop attempt per charge + (number of rings)/20 ring-flip attempts.
