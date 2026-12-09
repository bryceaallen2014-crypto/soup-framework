# v159 pre-registration: self-balancing filling of the cavitation bubble (user: light inside rapidly rebalances what comes in)
Model: light enters freely; knots tunnel through the wall with odds exp(-B(a)), B(a) from v158 (interpolated; 8 points).
Wall stretch relaxes as the bubble fills: a(s) = 1 + (a0 - 1)(1 - s)^q, s = fraction of final light inside (0..1),
q = 1 (linear: tension ~ pressure difference ~ 1 - s) [q = 2 reported as a shape check].
Matter ratio = bias 3.42e-5 x integral_0^1 exp(-B(a(s))) ds. Needed 1.5e-10 (v104).
Property built in (stated, not claimed as a result): independent of opening speed (depends only on a0 and shape).
F1 (derived, reported): a0* (the tearing stretch at opening) giving the needed ratio, for q = 1 and q = 2.
F2: a0* lies within the range B(a) was computed (1.0-2.0) for both q. Sets the target for the soup's cohesion law.
