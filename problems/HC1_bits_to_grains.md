# HC1: are the grains the inside view of a three-state code on the horizon? (design note, 11 Dec 2026, after v335)

User (11 Dec, 23:06): grains are not intuitive. What is: one spherical horizon holding a finite number of bits that must be
"paid back", splayed out across 3D space. If it runs on bits, what does that look like in 3D? Can it replace the grains?

## The picture
Holography: the information inside a region is capped by its surface area; interior points are encoded across large boundary
patches; distance = how correlated the boundary bits are. Gyre's ledger is three-state, and three-state units (qutrits) are the
natural size of holographic error-correcting codes (the three-qutrit code of Almheiri-Dong-Harlow 2015) - a coincidence in Gyre's
favour. Known gap between the two camps: causal sets (grains) count entanglement by volume unless cut off by hand; a code caps
it at area. Bridge idea: grains = the inside view of a three-state code, randomness included.

## What could go wrong (stated before testing)
- A fully scrambled set of horizon bits is known to behave like a black hole (Page): no interior space, just a thermal blob.
  If so, "bits alone" do not make space; the interior needs a structured, low-scramble state - wiring that someone chooses.
- A code wired on a regular lattice gives direction-dependent "area" (a cubic lattice counts a diagonal cut sqrt3 times more
  than an axis cut). Isotropic space then needs the wiring itself to be random - grains again, in a new role.

## Test v336 (code/bits_predeclared.md)
B1 scrambled sphere: do random qutrits on a sphere encode a flat interior or a black hole?
B2 isotropy: does random (Poisson) wiring give direction-independent area where a lattice does not?
B3 area law: does a code wired through random grains cap bulk regions by area (r^2) not volume (r^3)?

## Result v336 (code/bits_predeclared.md, SHA on file; code/bits.py, bits.json): PARTIAL
- B1 FAIL: 12 random qutrits on a sphere: cap entropy follows the Page tent (min(k, 12-k) ln 3, residual 0.17) not a flat interior
  (residual 3.28). A fully scrambled horizon encodes a black hole: one thermal blob, no room, no distances. "Bits alone" do not
  make space; the bits must be mostly UNscrambled, in a structured pattern.
- B2 PASS: with random-qutrit tensors on the wiring, a region's information = min-cut x ln 3. Through Poisson grain wiring the cut
  is direction-blind (max/min 1.12 over 24 directions, statistical scatter); through a cubic lattice it is not (1.43: diagonal cuts
  cost more). Randomness is what makes space look the same in every direction.
- B3 FAIL as worded: information reachable from a bulk ball scales as r^1.79 (bar 1.8-2.2) while the grains inside grow as ~r^3;
  cut/r^2 droops 18.7 -> 15.0 (small-r discreteness, large r near the shell). Physically an area law, recorded as a FAIL.
Reading: the user's picture works as the outside description (finite bits on the horizon, area caps), but to make isotropic 3D
space the bits need random wiring - and that random wiring is exactly what the grains are. Grains change role: from "added by
hand" to "the code's wiring", and the code supplies the area cap causal sets lack.

## Result v337 (code/sponge_predeclared.md, SHA on file; code/sponge.py, sponge.json): PASS (toy, caps only)
User's idea (23:19): the boundary pattern is like a sponge. Qutrit graph states on N = 200-1600 sphere points, exact entropies.
| pattern | how a cap's information grows | reads as |
|---|---|---|
| self-similar sponge, links ~ 1/d^2 (every scale equal) | N^0.92; curve N f(1-f) within 11%; height 0.28 N (flat ball 0.25 N) | FLAT |
| self-similar, ~ 1/d^2.5 | N^0.86; parabola shape, 0.78 of flat height | FLAT (borderline) |
| self-similar, ~ 1/d^3, 1/d^3.5 | N^0.69, N^0.60 with log growth | SADDLE (AdS-like) |
| fixed pore size | N^0.54, flat ratio | SHELL |
| critical percolation | N^0.41 | SHELL |
| dense random (control) | exact tent, N^1.00 | BLACK HOLE |
The exponent 2 that works is the one where a 2D surface gets equal linking at every scale - the exact self-similar sponge.
Steeper sponges give the saddle universes holography already knows; one pore size gives a hollow shell; full scrambling a black
hole. Caveats: caps alone do not determine an interior; graph states are special; the result may be the kernel's geometry; two of
six patterns passed. Decisive next: two separated caps - a flat interior predicts their mutual information switches on at a
specific separation (two disks vs a connecting tube).

## Result v338 (code/twocap_predeclared.md; code/twocap.py, flat_twocap.py, twocap.json): FAIL as pre-registered - near miss
Two opposite caps of the 1/d^2 sponge, N 800-3200, against the flat-ball catenoid prediction computed in advance.
| cap fraction f | 0.15 | 0.20 | 0.25 | 0.30 | 0.35 | 0.40 | 0.45 |
|---|---|---|---|---|---|---|---|
| sponge I/N (N 3200) | 0.011 | 0.026 | 0.066 | 0.126 | 0.213 | 0.310 | 0.417 |
| flat ball | 0 | 0 | 0 | 0.068 | 0.178 | 0.292 | 0.405 |
| black hole | 0 | 0 | 0 | 0.20 | 0.40 | 0.60 | 0.80 |
- M2 PASS: above the switch-on, flat within 6%, black hole ruled out.
- L1 PASS: single-cap amplitude 1.156 -> 1.067 -> 1.024 (exact flat = 1), exponent 0.88 -> 0.95: converging on a flat ball.
- M1 FAIL: below the switch-on, ~1% of the bits stay shared and the fraction does not shrink with N.
## Pause and analyse
Diagnosis: links at every scale include a fixed share of direct links between opposite sides of the sphere. In the interior they
act as shortcuts: tiny tunnels that let distant regions share information without a connecting surface. Everything else looks
like flat space, increasingly so as N grows.
Possible fixes: (a) cut the kernel off at long range - new and needs a reason, not a fit; (b) read it as physics: flat space plus a
thin sprinkle of shortcuts (the ER = EPR idea that entanglement and tiny wormholes are the same thing); (c) test whether the
residual tracks the antipodal link count exactly (a direct diagnosis).
Decision: recorded as FAIL. The sponge reproduces flat space's large-scale information structure, with a persistent ~1% excess of
long-range sharing. Next step is diagnosis (c) before any fix.

## Result v339 (code/shortcut_predeclared.md; code/shortcut.py, twocap_lib.py, shortcut.json): FAIL - and the reading flips
| f (N 3200) | 0.15 | 0.20 | 0.25 | 0.30 | 0.35 | 0.40 | 0.45 |
|---|---|---|---|---|---|---|---|
| sponge I/N | 0.011 | 0.026 | 0.066 | 0.126 | 0.213 | 0.310 | 0.417 |
| direct cap-to-cap links deleted | 0.003 | 0.010 | 0.027 | 0.052 | 0.079 | 0.090 | 0.070 |
| flat ball | 0 | 0 | 0 | 0.068 | 0.178 | 0.292 | 0.405 |
Deleting the direct links removes most of the residual (D1 still fails: 0.0034 > 0.002) but also most of the flat agreement. So the
long links are not shortcuts spoiling flat space - they are how this toy builds the interior connection at all. A graph state has no
bulk: whatever connects opposite caps has to be direct links, present at every cap size, so the switch-on is smooth.
## Pause and analyse
Diagnosis: in holography the sharp switch-on (two disks -> one tube) comes from many degrees of freedom per site; with one qutrit
per site, the transition is smeared. That fits: the residual's size is set per site and does not shrink with N.
Possible fix (testable, not a tweak): m qutrits per site (each site m copies, independent links), bond dimension 3^m. Prediction if
the reading is right: the onset sharpens toward f = 0.267 as m grows, below-switch-on sharing per bit falls, above-switch-on stays flat.
Decision: keep v338 as FAIL; the shortcut reading is withdrawn; next test is the m-qutrit sharpening.

## Result v340 (code/sharpen_predeclared.md; code/sharpen.py, sharpen.json): FAIL
| qutrits per site m (N 800) | 1 | 2 | 3 |
|---|---|---|---|
| sharing per qutrit, f 0.15 (flat: 0) | 0.0108 | 0.0092 | 0.0086 |
| sharing per qutrit, f 0.40 (flat 0.29-0.31) | 0.274 | 0.316 | 0.329 |
| single-cap amplitude k (flat 1) | 0.94 | 1.04 | 1.07 |
S1 FAIL: 20% drop, not 50%. S2 PASS: large caps stay flat. N 1600 the same.
## Pause and analyse
Diagnosis: the v339 explanation (one qutrit per site smears the switch) is mostly wrong. The leftover long-range sharing belongs
to the sponge itself: the same long links that build the interior tube also link small opposite caps directly.
Possible fixes: a different kernel (e.g. links fading faster only beyond some scale) - but any cutoff must come from Gyre, not be
chosen to pass; or read it as a prediction: horizon bits linked like this give flat space plus faint long-range correlations.
Decision: HC1 stands as PARTIAL - the user's sponge gives a flat-like interior at large scales (single caps exact; two caps within
6-8% above switch-on) with a built-in ~1% long-range sharing below it. Not a perfect flat ball; the best result of the line.

## Result v341 (code/routed_predeclared.md; code/routed.py, routed.json): FAIL (W2) - leak fixed
Links routed through interior Poisson grains (flat ball as input), information = min-cut. I / S_half for two opposite caps:
| f | <= 0.25 | 0.30 | 0.35 | 0.40 | 0.45 |
|---|---|---|---|---|---|
| R 8 | 0 | 0.20 | 0.36 | 0.44 | 0.83 |
| R 10 | 0 | 0.16 | 0.37 | 0.66 | 1.00 |
| R 12 | 0 | 0.15 | 0.50 | 0.75 | 1.03 |
| flat ball | 0 | 0.26 | 0.70 | 1.14 | 1.58 |
W1 PASS (zero early sharing - the leak is gone), W3 PASS (switch-on between 0.25 and 0.30), W2 FAIL (65-71% of flat above it).
## Pause and analyse
Diagnosis: the gap shrinks steadily with ball size (f 0.40: 39% -> 58% -> 65% of flat), the signature of a finite, coarse ball: the
boundary is a one-grain-thick shell and caps have few hundred grains, so the connecting tube is under-resolved.
Possible fix: larger balls (R 16-20) or a thicker boundary layer, same criteria - a resolution check, not a change of rules.
Decision: FAIL recorded. The physics point stands: routing through interior grains removes the long-range leak the boundary-only
sponge could not. HC1 picture: horizon bits as the outside description, random interior grains as their wiring.

## Result v342 (code/routed2_predeclared.md; code/routed2.py, routed2.json): FAIL (W2) - slow approach to flat
Sharing at f 0.40 as a share of the flat ball: R 8 39%, R 10 58%, R 12 65%, R 16 69%, R 20 73%. Fit a + b/R -> 97.5% (reported only).
Early sharing zero and switch-on at 0.25-0.30 at every size.
## Pause and analyse
Diagnosis: a 1/R approach, as expected from a boundary one grain thick (the cut near the edge costs extra per unit area at small R).
Possible fix: none needed as physics; a thicker boundary layer or R ~ 40+ would test convergence, at high cost. Not run.
Decision: FAIL recorded; the extrapolation supports, but does not demonstrate, convergence to the flat ball.
## Thread summary (v336-v342, 11-12 Dec)
- Scrambled horizon bits = a black hole (v336). Random wiring makes space direction-blind; a lattice does not (v336).
- A self-similar sponge of horizon bits (links at every scale, 1/d^2) encodes a flat-like interior: single caps exactly flat as N
  grows, two caps within 6-8% above the switch-on (v337-v338), but direct long links leak ~1% sharing between small far patches,
  built into the sponge (v339-v340).
- Routing those links through interior grains removes the leak exactly and puts the switch-on in the right place; the amount above
  it approaches flat slowly (73% at R 20, ~97% extrapolated) (v341-v342).
Picture recorded: the user's horizon bits are the outside description; the grains are their random wiring. Interior flatness was an
input in v341-v342; whether a boundary pattern selects it (the sponge's hint) stays open.

## Result v343 (code/curvsel_predeclared.md; code/curvsel.py, curvsel.json): INVALID
Question: does the sponge's boundary data pick the interior's curvature (kappa > 0 closed, 0 flat, < 0 open)?
The pre-registered validity check failed: in flat space the solver matched the flat disk exactly but the flat two-cap value at
f 0.45 only to 4.9% (bar 2%); the optimiser also misbehaved at kappa -0.8, -0.9, 0.9-1.0. The raw best fit (kappa 0.30, closed)
is not a result. A second issue seen only after running: the f 0.30 two-cap point sits in the smoothed switch-on (v339-v340)
and pulls any fit toward more sharing - its treatment must be fixed in advance next time.
## Pause and analyse
Diagnosis: the two-cap tube near the rims is poorly resolved by an 80-point profile with box bounds; the solver can stall.
Possible fix: solve the minimal-surface equations as ODEs by shooting (exact for surfaces of revolution), validate on flat disks,
catenoids and known hyperbolic values, then rerun with an advance rule for points near the switch-on (e.g. use only f >= 0.35).
Decision: v343 recorded INVALID; the curvature question stays open.

## Result v344 (code/curvsel2_predeclared.md; code/msurf.py, curvsel2.py, curvsel2.json): CURVED SELECTED (closed)
Exact solver (validated to ~1e-9). Interior family: closed (kappa > 0) - flat (0) - open (< 0). Sponge data (v338) prefers
kappa = 0.15 (0.10-0.15), chi2 2.0 for 7 points; flat chi2 12.2, excluded. Both data halves agree (singles 0.10, two-cap 0.20).
Diagnostic (not scored): N 800 / 1600 / 3200 -> best 0.20 / 0.15 / 0.15, flat penalty 22.6 / 12.9 / 12.2.
## Pause and analyse
Diagnosis: the sponge's caps hold slightly less information at small size and its opposite caps share slightly more than a flat
ball - exactly the signature of positive curvature (geodesic disks shrink, tubes get cheaper). The drift toward flat with N is slow
and may plateau.
Possible readings / fixes: (a) finite size - needs N far beyond 3200 to tell; (b) kernel - alpha between 2 and 2.5 changes how much
long-range linking there is and may tune the curvature (v337: alpha 2.5 sat lower), so "flat" might pick out one alpha - but that
must be predicted, not fitted; (c) real - a horizon's interior being closed is natural for de Sitter, whose global space is a 3-sphere.
Questions for the user: is a closed interior acceptable (it contradicts prediction 5, open space, and today's flatness bounds if the
toy boundary is our horizon), or should the next test ask which kernel exponent gives flat and whether Gyre can predict it?
Decision: recorded as CURVED (closed); HC1's "sponge chooses flat" claim is not supported at these sizes.
