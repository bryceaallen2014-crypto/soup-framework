# A1: knots formed by shedding from a mother knot (design note, 11 Dec 2026, after v333)

User's picture (9 Dec): like aerosolization, or small vortices spinning off a big one, the particles we see were shed from one
large "mother" knot as the bubble expanded. Twist is roughly conserved, so the mother carried the universe's total, and the cascade
leaves a spread of sizes - possibly a handle on masses and the three generations.

## What Gyre already has (so A1 can lean on it)
- Knots are held open by the gyre's own light (Faddeev-Skyrme energy, knot/knot.py, 4 Dec); on the grain lattice a knot only a few
  grains wide unwinds (v178-v180). So shed knots must be many grains across: with the smoothing window 1.2e-21 - 1e-19 m (v314),
  a proton-sized knot (~1e-15 m) is 10^4 - 10^6 grains wide. No conflict.
- The conserved twist is the knot's linking (Hopf) charge Q. Particles = Q = +1 knots, antiparticles = Q = -1.

## What real physics already shows (the analogy is not hypothetical)
- Knotted vortices in water untie themselves by reconnection, splitting into separate unlinked rings while most of their twist
  (helicity) survives, moved to finer scales (Kleckner & Irvine 2013; Scheeler et al. 2014).
- Superfluid vortex tangles and cosmic-string networks shed loops continuously; the loops settle into a scale-free (power-law)
  size distribution set by the expansion, not a few preferred sizes.
- For Faddeev-Skyrme knots the minimum energy grows slower than the charge: E >= c |Q|^(3/4) (Vakulenko-Kapitanski bound; computed
  knots follow it closely).

## Three consequences, before any computation
1. Fission costs energy. Because E ~ Q^(3/4) is concave, splitting charge Q into n pieces raises the energy by n^(1/4).
   A mother knot never sheds on its own; shedding needs outside work - stretching by expansion. So in Gyre shedding is tied to an
   epoch of fast stretching (inflation / reheating), and stops after it. This matches the snowglobe record (v295-v297: grains
   frozen since BBN).
2. Net charge can be zero. Shedding by reconnection makes knots in +Q / -Q pairs (like pair creation). "The mother carries the
   universe's total" then means the total is ~0 and the matter excess needs a separate bias (already route B, v286-v287).
3. Generations as higher-charge knots fail on arithmetic. Lepton masses run 1 : 207 : 3477. With E ~ Q^(3/4) that needs
   Q ~ 1 : 1,200 : 52,000 - huge, unstable-looking knots, while the cascade's natural products are small Q. Generations would
   have to be excited states of the same Q = 1 knot (vibration or twist modes), not shed sizes.

## Proposed tests (pre-register each before running)
- A1-T1 (cheap, toy): fission energetics. Faddeev-Skyrme minimal energies for Q = 1..4 on the existing knot code; confirm
  E(Q) is concave and compute the stretching work needed per shed Q = 1 knot. Kill: if E(Q) is convex (fission free), consequence 1
  is wrong and shedding is spontaneous.
- A1-T2 (moderate): shedding cascade toy - a stretched mother loop in an expanding box with reconnection rules conserving Q.
  Measure the daughter size/charge distribution. Kill for "masses from shedding": a power-law spectrum with no preferred sizes
  (expected from cosmic strings) means the cascade fixes no masses.
- A1-T3 (moderate): excited states of the Q = 1 knot. Lowest vibration / twist modes of knot.py's Hopfion; do the mode energy
  ratios come anywhere near 207 and 3477? Kill: ratios O(1) (expected for soliton modes) - generations are not knot excitations.

## Honest expectation
T1 almost certainly confirms concavity (it is a theorem-backed bound). T2 likely gives a power law. T3 likely gives O(1) ratios.
So A1 most likely ends as: shedding is a consistent, expansion-driven origin for knots (structure, again), but it does not set
particle masses or generations (sizes, again). Worth running because a surprise in T2 or T3 would be the first size Gyre derives.

## Result v334 (pre-registered code/knot/shed_predeclared.md + amendment; code/knot/knotQ.py, shed.py, shed.json): PARTIAL
- T1 PASS: E(1) 1.197, E(2) 1.958, E(3) <= 2.766 (grid h 0.127, near published minima). Concave, E ~ Q^0.76. Splitting costs
  0.37 E1 (2 -> 1+1), 0.33 E1 (3 -> 1+2), 0.69 E1 (3 -> 1+1+1). Shedding needs outside work: expansion stretching.
- T3 FAIL for generations: stable excitations of the Q = 1 knot stop at 3 E1 (above that it emits a knot-antiknot pair), far below
  207 and 3477; mu -> eee < 1e-12 rules out that decay route anyway. Breathing mode omega 0.61 per soliton length (O(1), as
  expected for solitons).
- Process: the first grid (h 0.175) unwound even Q = 1 (v179 effect) - invalid, amendment registered; the (1,3) start for Q = 3
  unwound and was excluded; long runs capped (energies are upper bounds, conservative for T1).
Decision: the shedding picture is a consistent, expansion-driven ORIGIN for knots (structure). It does not set masses or
generations (sizes). T2 (cascade spectrum) left open, expected power law.
