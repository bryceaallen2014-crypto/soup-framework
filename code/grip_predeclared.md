# Can EM-style contact make a friction lock (self-locking, capstan)? — pre-declared (2026-12-07)
Picture (Bryce): EM locks knots the way friction does: pressing against something gives leverage/grip
(holding a person against a wall with one hand).

Model (declared now): NO friction is put in. Only pure repulsion (EM-like contact, V = eps*(sigma/r)^12) between beads.
A strand = chain of beads (stiff bonds, weak bending), repelling a fixed post (a cylinder made of beads, 45 per ring)
and repelling itself (so it cannot pass through itself). The strand wraps the post by an angle theta along a gentle helix.
One end is held with force T_hold, the other pulled with T_load, raised step by step (log grid) until the strand slips
(contact bead slides by more than one post spacing). Quasi-static: energy minimised at every step (no dissipation).
Any grip that appears must come from bumpy repulsion alone (corrugation), i.e. emergent friction.
Two cases: commensurate (strand bead spacing = post spacing at the strand's radius, measured from a relaxed wrap)
and incommensurate (spacing x 1.309).
Wraps theta = 0.5pi, pi, 2pi, 3pi, 4pi (1/4 to 2 turns); T_hold = 1 and 4.

Q1 Emergent friction: commensurate slip ratio T_load/T_hold at theta = pi is >= 1.2.
Q2 Capstan: commensurate ln(ratio) vs theta is a straight line (R^2 >= 0.95) with slope mu > 0, i.e. grip grows
   exponentially with wraps.
Q3 Self-locking (grip proportional to press): commensurate ratio at T_hold=4 within 20% of ratio at T_hold=1
   for theta >= pi (friction proportional to load means the ratio does not depend on load).
Q4 Lubricated sea: incommensurate grip much weaker: mu_incomm < 0.5 * mu_comm. (Superlubricity is known physics;
   this links to the earlier "lubricated medium" idea.)
Q5 Proton: wraps needed for an e^150 force amplification = 150 / (2*pi*mu_comm). PASS if <= 3 wraps.
   Caveat declared now: a force-amplification ratio is not the same as a thermal lifetime exponent; equating them is an
   extra assumption, so Q5 is at best suggestive.
