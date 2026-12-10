# SG1 brainstorm: strong gravity (paper stage, METHOD.md step 1b), 2026-12-08

**Trigger:** the one-function refractive metric (clock rate 1/K, space stretch K, K = exp(r_s/r)) fails the GW250114
ringdown at 3.5-5.3 sigma; it has no horizon and cannot spin.

## Constraints any fix must meet
- Keep the weak-field passes: light bending 1.75", Mercury 43"/century (beta = gamma = 1).
- Exact Schwarzschild/Kerr behaviour near merger remnants (ringdown within ~2%, EHT shadows within ~1 sigma).
- Frame dragging around Earth as measured by Gravity Probe B.
- Boundary-surface principle (user, 2026-12-08): inside the bubble physics is ordinary; 2D<->3D translation only at the boundary.

## Failure diagnosis
Missing ingredient(s), not a wrong parameter. Retuning the exponential law is ruled out.

## Candidates and kill tests
**A. Radial inflow ("river model"): the gyre flows into masses at escape speed and is translated back into the 2D layer.**
Gullstrand-Painleve form of Schwarzschild is exactly this with a uniform medium. Continuity check:
- Uniform medium -> it must disappear *everywhere* along the way, at rate 1.5 sqrt(2GM/r^3):
  every ~27 days at Earth's orbit, every ~1 s near the Sun's surface, every ~6 min at Earth's surface.
  The drain is spread through all of space, not at a boundary.
- No drain -> density must fall as r^-1.5 (1000x thinner at 100 AU than at 1 AU): no uniform empty space.
- Result: **FAIL on paper** as "translated back at the boundary". It survives only if every point of space exchanges
  medium with the 2D layer, which contradicts the boundary-surface principle. Not simulated.

**B. Static thickening with two independent responses (clock rate and light speed split at second order).**
Exact Schwarzschild outside the horizon is a static medium with index n = (1+x)^3/(1-x), x = r_s/4r, which matches
exp(r_s/r) to first order (both give the solar-system passes) and has a true horizon where n -> infinity (light and
clocks freeze there, seen from outside). But GR's clock^2 x space-stretch product is 0.999 at 10 r_s, 0.986 at 3 r_s,
0.879 at r_s, whereas the gyre's one-function form forces exactly 1. So the gyre needs knots' clocks and light's speed
to respond to thickening slightly differently. Kill test (paper): does the gyre's knot clock (v171 de Broglie clock)
respond to thickening differently from light at second order? If they are forced equal, B dies.

**C. Swirl: the medium circulates around spinning masses (frame dragging).**
Needed for Kerr. Swirling flow has zero divergence, so it needs **no drain at all** (no conflict with the boundary
principle), and the gyre is already a superfluid (v150). Kill test (paper): does a spinning knot in the gyre set up
circulation with the 1/r^3 falloff of Lense-Thirring frame dragging, at a strength comparable with Gravity Probe B?

## Ranking and next step
B and C survive; A is parked (revive only if a reason appears for space-wide exchange with the 2D layer).
Order: B first (cheap, decides whether the static part can match GR at all), then C. Variant budget 3 each.
Honest framing: if B and C pass, the gyre reproduces GR's black holes; it does not yet predict anything beyond GR.

## Candidate D (user, 2026-12-08 21:51): knots are 2D flow OUT, black holes are 2D flow IN
A source-sink circulation: knots are where the 2D sea emerges into the bubble; black holes are where it returns.
- **Sign works.** Exterior gravity depends on the flow speed squared, so outward flow at escape speed gives the same
  attraction outside as inward flow (outgoing and ingoing Painleve forms describe the same exterior). Inflow makes a
  black-hole horizon; outflow makes the time-reversed (white-hole-type) surface. This matches the proposal's symmetry.
- **Strength law fails if the source is only at the knot.** Flow from a point source spreads out: v ~ 1/r^2 in 3D
  (pull ~ 1/r^5) or v ~ 1/r in a 2D sheet (pull ~ 1/r^3). Newton needs v ~ r^-1/2 (pull ~ 1/r^2), which requires the
  medium to be created all along the way at rate 1.5 sqrt(2GM/r^3), i.e. throughout space around every mass.
- **Open framework choice:** D works only if 2D<->3D exchange happens at every point of space (natural in a
  holographic projection, where every 3D point is encoded in the 2D sea), which conflicts with the boundary-surface
  principle (exchange only at the boundary). Needs the user's decision before any test.
- Possible cosmological consequence worth a kill test later: net knot outflow minus black-hole inflow as a driver of expansion.

## Candidate E (user, 2026-12-08 21:56-22:06): sponge space with self-shielding knots
- **Sponge:** gyre is dense around bodies and thin between them. With knots as the only sources ("knots flow out"),
  conserved outflow with density ~ r^-3/2 gives flow speed ~ r^-1/2, i.e. Newton's 1/r^2 pull, with no drain or
  creation in empty space (keeps the boundary-surface principle: knots act as tiny pieces of boundary).
- **Requirement:** light and clocks must not feel density itself (radar timing, clock and light-speed tests agree with
  GR to ~1e-5). Annual density change at Earth ~5% (orbit eccentricity) vs clock constancy ~1e-16 -> knot sensitivity to
  density below ~1e-15: shielding must be exact, not partial.
- **Self-shielding (user): knots adjust their surroundings like repelling magnets** that settle to the same gap after
  any push. Distinguish *stability* (returns to the set point; jitter averages out, allowed) from *set-point drift*
  (the settled gap moves when the surrounding push changes; constrained to ~1e-15).
- **Residual tension (user):** settled magnets still hold tension because something (weight, table) confines them, so
  the set point is a balance between the knot's own push and the medium's confinement. It drifts unless both respond
  to thinning in exactly the same way. The stored tension is real energy: candidate reading is that the residual
  tension around settled knots IS the thickening around masses, i.e. gravity as the medium's leftover strain
  (cf. Sakharov's "metric elasticity"; the gyre's Sakharov route for G failed earlier, so the strength must come
  from elsewhere).
- **Existing hint:** v171 knot clock changed only ~0.8% under stretch (stiff, magnet-like), far from 1e-15, and stretch
  is not the same as thinning.
- **Kill tests, in order:** (1) does the gyre have any built-in scale other than grain spacing? If not, thinning
  rescales knots, light and clocks together (exact set point, Dicke-style local units). (2) Force from density
  *differences* around the Sun: equal to Newton's pull (pass) or an extra force excluded by Cassini (fail).
- **Strong fields shift the set point (user, 22:09):** particles do behave differently in strong electromagnetic fields
  (dressed/effective mass of an electron in an intense laser, m*^2 = m^2 (1 + a0^2/2) for linear polarization, a0 = field
  strength parameter; vacuum birefringence near magnetars; pair creation near the Schwinger field ~1.3e18 V/m).
  Consistency requirement for candidate E: the knot's set point must shift in a strong EM field by the measured/QED amount,
  yet not at all under gyre thinning (gravity). Natural reading: EM pushes on the knot's own twist (charge), a direct force
  on one side of the balance; thinning rescales both sides equally. Test later: the gyre's dressed-mass shift vs QED.
