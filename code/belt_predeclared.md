# Twisted diaphragm on a swivel: belt trick, pull, and the rim — pre-declared (2026-12-07)
Picture (Bryce): the knot is a stretchy, twistable diaphragm; its throat sits in a swivel mount (the medium); the pull on
the far end keeps it twisted and tight, and leaves tension on the medium.

Model (declared now): a tether of N=30 short segments. Each segment carries a full 3D frame (the swivel), so the sea's local
element is a rotation. Link energy = Kb*(bend part)^2 + Kt*(twist part)^2 of the relative rotation (quaternion vector part),
Kb=1, Kt=3, segment length 1. Segment 0 is clamped to the medium; segment N is clamped to the knot (frame fixed).
Pull: energy -F*(end height along the tether axis); the end is free to move, its frame is not.
"One unit" of twist = the knot end turned 360 deg (2pi); "two units" = 720 deg (4pi). Both ends look identical as frames.
No self-avoidance (the tether may pass through itself), as in the standard belt trick argument.

B1 (one unit can't untie): 2pi state, F=0, 20 randomly perturbed starts, relax (gradient descent with decaying noise).
   PASS if every final energy >= 0.9 x floor, floor = Kb*N*sin^2(pi/N) = 0.327. It may trade twist for coiling.
   Note: guaranteed by topology once the element is a 3D frame (SO(3) has two kinds of loops). This checks the code and
   shows the effect; the physics claim is that a swivel-type medium implies it.
B2 (two units can untie): 4pi state, F=0, same procedure. PASS if >= 50% of starts reach E < 0.01 x starting energy.
   B1 + B2 together = Dirac's belt trick = the spin-1/2 rule (360 deg is not "nothing", 720 deg is).
P1 (pull keeps it tight): 2pi state, relax at F in {0,0.05,0.1,0.2,0.5,1,2}; twist kept = twist turns at the end / 1.
   PASS if kept <= 0.6 at F=0 (slumps into coils; Kt/Kb=3 exceeds the clamped-rod buckling ratio ~1.43) and >= 0.9 at F=2.
P2 (pull raises the rim): 4pi state. Barrier to untie = highest energy along the minimum-energy path (nudged elastic band,
   climbing image, initial path = the F=0 untying trajectory) minus the energy of the straight twisted state, at
   F in {0.5,1,2,3,4} (only where the straight twisted state is itself stable). PASS if the barrier rises with F at each step.
P3 (enough rim for a proton?): the lifetime exponent = barrier / jiggle energy. Assumption declared now: jiggle energy = U,
   twist stiffness = K, and K/U = 20.46 (the v87 hypercharge value). Proton needs exponent >= ~150, i.e. barrier/Kt >= 7.3.
   PASS if that is reached at a natural pull, F <= Kt (=3). Otherwise FAIL (pull would have to be put in by hand).
