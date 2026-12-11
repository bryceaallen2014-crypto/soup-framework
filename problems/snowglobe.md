# The snowglobe: finite bubble outside, infinite open space inside (adopted as working picture, 10 Dec 2026)

## The picture (Bryce, 10 Dec 2026)
Our universe is a bubble - a snowglobe seen from outside, finite and growing - but infinite seen from inside. The infinity belongs
to the inside perspective: insiders define "now" as equal time since the bubble formed, and that "now" stretches forever toward the
wall without reaching it (Coleman-De Luccia bubble geometry; cf. Poincare's sphere with shrinking rulers). It fits the Gyre outline:
the bubble may come from a black hole's bounce (C10, v225), and its boundary carries the 2D ledger.

Hall of mirrors considered and set aside (10 Dec): a wrap-around space would show repeats; none are seen - CMB circle searches put any
loop through us beyond 98.5% of the CMB diameter (COMPACT 2022). Gyre's handedness (weak force, matter sign, clockwise 0.209 deg)
would in any case forbid true (flipping) mirrors. An infinite interior needs no wrap-around.

## v248 (pre-registered, code/snowglobe_predeclared.md): the curvature test - PASS (not killed; sign as predicted at 1.5 sigma)
Prediction: space inside is OPEN, Omega_k > 0. Kill line: closed curvature Omega_k < -1e-4 at > 3 sigma (Kleban & Schillo 2012).
Size of Omega_k is not predicted.
Own fit (DESI DR2 BAO + compressed Planck + Pantheon+; code/snowglobe.py, snowglobe.json):
  Omega_k = 0.0018 +- 0.0012 - open side, 1.5 sigma from flat; Omega_k = -1e-4 disfavoured by delta chi2 = 2.5 (not a kill).
  Agrees with DESI DR2 + CMB (2.1 +- 1.1 e-3; pull -0.2).
Next decider: surveys reaching sigma(Omega_k) ~ 1e-3 or better (DESI final, Euclid, 21 cm). A clear closed result kills the snowglobe.


## v249 (pre-registered, code/bounce_curv_predeclared.md): conflict with the black-hole bounce origin - FORK
Literature: Poplawski's torsion bounce (the Gyre origin, C10, v225) produces a CLOSED (k = +1), nearly flat universe beyond the horizon
- finite volume, a 3-sphere. The snowglobe needs OPEN, infinite space. Two Gyre pieces now predict opposite signs of curvature.
FORK SG (to be decided by data, not taste):
- SG-open (snowglobe): infinite open interior; origin by bubble nucleation (Coleman-De Luccia) rather than a plain collapse bounce;
  dies if Omega_k < -1e-4 at 3 sigma.
- SG-closed (bounce): finite closed interior (a 3-sphere, "infinite-looking" only because it is far larger than our horizon); dies if
  Omega_k > +1e-4 at 3 sigma.
Data now: Omega_k = 0.0018 +- 0.0012 (v248) - leans open, 1.4-1.6 sigma from either kill line. Next surveys (sigma ~ 1e-3 and below)
can decide. Until then both branches stay; the snowglobe remains the working picture by the user's choice (10 Dec).
Possible reconciliation to test later: a black-hole interior that nucleates an open bubble (bounce first, then a CDL bubble inside).


## Model picture recorded 10 Dec 2026 (user's ideas; literature-checked, no test yet)
Three layers (resolves fork SG toward SG-open without dropping the black-hole origin):
  parent universe -> black hole (its 2D ledger overflows) -> child region, a separate part of the 2D sea, growing behind the horizon
  -> our open snowglobe bubble, born at a point inside that child region.
- Why open: a bubble that grows from a point is Coleman-De Luccia geometry - open and infinite inside. Poplawski's universe is closed
  because the collapsed matter itself re-expands; here the black hole feeds NEW space instead.
- Literature match: false-vacuum "child universes" that inflate behind black-hole horizons, causally disconnected from the parent
  (Blau-Guendelman-Guth 1987; Farhi-Guth 1987; Garriga-Vilenkin-Zhang 2016). The child region may itself be closed; open bubbles
  nucleating inside it give our open interior.
- Continuous feeding (Gyre claim, beyond standard GR): once disconnected, nothing reaches the child through 3D space; Gyre's ledger is
  not in 3D space, so feeding through the 2D sea is allowed in the model. Candidate imprint: a steady drain setting Lambda (idea only).
Distributed boundary (3D view of a 2D boundary):
- Each observer has their own cosmic event horizon (~16 Gly, centred on them): the snowglobe's "glass" is a relation, not a place.
- Every black hole horizon is a piece of 2D boundary inside the 3D space: the drains (3D -> 2D), and in this picture the doorways to
  child regions. So the boundary is porous and everywhere, not one shell.
- Budget: cosmic event horizon ~2.6e122 k vs everything inside (dominated by supermassive black holes) ~3.1e104 k (Egan & Lineweaver
  2010): the ledger sits almost entirely on horizons; black holes are small but the only places writing the interior back to 2D now.
Open tests: bubble-collision discs on the CMB (if neighbouring bubbles nucleated in the same child region); signs of draining at black
holes (area steps of 4 ln 3, v218; merger energy budgets); open curvature (v248).

## v250 (pre-registered, code/collide_predeclared.md): bubble collisions - not killed
N ~ gamma sqrt(Omega_k) (H_f/H_i)^2; WMAP N_s < 1.6 => gamma (H_f/H_i)^2 < 38 at Omega_k = 0.0018. With a Planck-density child region
and inflation at the current tensor limit, gamma < 7e-8 (natural). Joint signature: collisions and open curvature rise and fall
together; a collision disc with flat or closed space would contradict the picture.

## v251 (pre-registered, code/hde_predeclared.md): does the horizon set dark energy? Smooth version - EXCLUDED
Li's holographic dark energy (dark energy fixed by the size of our future event horizon - the snowglobe's glass). Best fit is worse
than plain Lambda by delta chi2 = +44 (profile over c confirms; early dark energy negligible). It crosses w = -1 the wrong way for
DESI: phantom today (-1.11), quintessence-like at z = 1 (-0.79); DESI prefers the reverse.
Pause and analyse. Diagnosis: tying the dark-energy density to the FUTURE horizon makes it grow as the horizon settles, giving the wrong
time history. Possible fixes: other horizon choices (Hubble radius - known to fail to accelerate; apparent horizon; Granda-Oliveros
cutoffs) - each a new model with its own free numbers, i.e. fishing. Decision: record; the horizon-dark-energy line is now closed in
noise form (v216, v217, v220) and smooth form (v251). The size coincidence rho_Lambda ~ M_P^2 H0^2 (1/Lambda ~ horizon information,
~1e122) is real but unexplained; Lambda stays an input.

## v252 (pre-registered, code/drain_predeclared.md): can black holes be draining? - constrained
- Mergers (GW250114): remnant horizon area exceeds the initial areas - no draining during mergers.
- X-ray binaries: draining mass would widen the orbits; they shrink. Bound: |Mdot|/M_BH < 1.6e-8 per year (A0620-00), i.e. no faster
  than ~6e7 years; old black holes push this to roughly the age of the universe.
Consequence for the picture: the drain carries INFORMATION, not mass-energy. The black hole keeps its mass in our universe; what crosses
into the child region is ledger content, and the child's energy is its own vacuum energy (as in the child-universe solutions, where
the outside mass never changes). "Continuous feeding" therefore means information flow, which no mass budget here can see.

## v253 (pre-registered, code/ccbh_predeclared.md): black holes as the dark energy - INCONCLUSIVE, leaning favourable
User's question: is dark energy tied to the black holes? Candidate: cosmologically coupled black holes (Farrah et al. 2023) - black-hole
interiors hold vacuum energy, masses grow as a^k, and the population acts as dark energy. In the three-layer picture the region
behind every horizon IS a vacuum-energy child region, so this fits naturally (energy grows with expansion; nothing drains - v252 safe).
- k = 3 (no free parameter; dark energy follows cumulative star formation): 2.4 better in chi2 than Lambda.
- k free: best k = 2.85, 5.9 better than Lambda (CPL with two parameters: 6.6); data demand k close to 3 (2.5 and 3.5 badly excluded).
Open before any claim: published limits on k (Gaia isolated black holes, LVK mass spectrum, binaries); baryon depletion; the
elliptical-galaxy evidence is disputed (arXiv:2506.19589).

## v254 (code/untie_predeclared.md; literature read first): the untying hypothesis - FAILED (U1)
Hypothesis: dark energy = medium in pure tension; matter compressed past the knot limit (v194) unties into it inside black holes; such
regions gain energy as a^3 (k = 3); neutron stars stay knotted (k = 0); dark energy tracks cumulative black-hole formation (v253).
Problem: STELLAR black holes reject k = 3. LIGO-Virgo-KAGRA masses give k < 2.1 (2 sigma), k = 3 at ~3.7 sigma tension (Amendola et
al. 2024, assuming formation above 2 Msun); Gaia BH1/BH2 would have formed below 2.2 Msun with 70-77% probability (Andrae & El-Badry
2023); globular cluster NGC 3201 strongly disfavours it (Rodriguez 2023).
Pause and analyse. Diagnosis: the hypothesis says every black-hole core unties, so stellar black holes must grow too - they do not
seem to. Possible fixes: (a) a mass threshold so only supermassive black holes couple (where the k ~ 3 evidence came from) - needs a
Gyre reason, otherwise ad hoc; note the AVERAGE density inside a horizon falls as 1/M^2 (stellar ~ nuclear density, supermassive
~ water), the opposite of what a density threshold would select; (b) coupling switches on slowly (age or size dependent) - more free
choices. Decision: record the failure; keep "dark energy = tension-state medium" as an interpretation, but black holes as its main
source is disfavoured at ~3 sigma. v253's favourable fit therefore does not stand on its own.


## v263 (pre-registered, code/curvfore_predeclared.md, SHA on file): when can curvature decide? - PASS (forecast as expected)
Literature read and disclosed in the pre-registration (DESI DR2 IV; Euclid XCIII; Leonard, Bull & Allison 2016; Waterhouse & Zibin
2008; Wilson et al. 2019). code/curvfore.py, curvfore.json.
| Data | sigma(Omega_k) | "Open" if today's hint is real |
|---|---|---|
| Now: DESI DR2 + CMB | 1.1e-3 | 1.6-1.9 sigma |
| DESI final + CMB (my estimate) | ~8e-4 | 2.2-2.6 sigma |
| Euclid alone | 3-4.4e-3 | < 1 sigma |
| Stage IV combined | ~5e-4 | 3.6-4.2 sigma |
| Stage V / cosmic-variance-limited BAO, 21 cm | ~1e-4 | 18-21 sigma |
| Cosmic-variance floor | 1.5-2e-5 | - |
- F1: crossing the +-1e-4 kill lines at 3 sigma needs sigma <= 3.3e-5 - below every planned survey, at the cosmic-variance floor.
- F2: if Omega_k really is ~0.002, Stage IV makes "open" ~4 sigma and Stage V settles it (~20 sigma), excluding the closed bounce.
- F3: if the universe is flat to ~1e-4, nothing ever decides between the snowglobe and the bounce; the snowglobe (sign only, no size)
  is falsifiable only by a clear CLOSED result.
Meaning: the snowglobe's fate rests on whether today's ~2 sigma open hint grows. The first strong verdict comes with Stage IV
combinations; the definitive one with a Stage V spectroscopic or 21 cm survey.

## User image (10 Dec 2026, 21:59) and v293 (pre-registered, code/honeycell_predeclared.md, SHA on file; code/honeycell.py)
Image: a fuzzy black-and-white honeycomb sheet of equal circles; a row still forming at the bottom, circles pushed into place;
zooming into one circle blacks out, a point of shimmering light expands until you are inside a low-resolution world that sharpens
into the everyday world. Reading recorded (framing, no principle adopted): honeycomb = branch H ledger; rows forming = ordered
growth (causal-set sequential growth / ledger growth, arrow of time); point expanding into a world = bubble nucleation (snowglobe,
v246/v248); low-res to clear = coarse-to-fine emergence / holographic decoding / horizon budget filling (v215).
v293 - is "our bubble is one cell of a honeycomb" testable through bubble collisions?
- R1 (cells are ledger cells, not shared spacetime): no collisions, no signature - untestable.
- R2 (packed bubbles in a parent false vacuum, near percolation, lambda/H_F^4 0.01-0.24): K1 NOT excluded - conservative expected
  number of visible collision discs 0.002 (WMAP allows < 4.0 at 95%). K2: allowed H_F/H_I up to ~10-65; for H_F/H_I ~ 1-3 and the
  open-curvature hint (Omega_k 0.0018) the expectation is 0.002-0.4 discs. Not a sharp prediction (H_F/H_I free).
- K3: a LITERAL tiling is Guth-Weinberg percolation - it needs extra inflation inside our bubble, which also hides curvature and
  collisions. Only "near-packed" honeycombs stay testable.
- Not computed: whether a regular six-neighbour arrangement survives as a sky pattern for an observer far from the nucleation centre.
Pause and analyse.
- Diagnosis: the honeycomb-of-bubbles picture is allowed but, like all bubble-collision models, its signal hinges on two unknowns
  (H_F/H_I and how close Omega_k sits to the observable floor). It adds no number Gyre does not already have.
- Possible next: compute the sky pattern of a regular neighbour lattice for a typical (boosted) observer - a six-/twelve-fold
  arrangement of discs would be a genuinely distinctive prediction if it survives projection.
- Decision: recorded as allowed framing; snowglobe's testable content stays open curvature (Omega_k > 0) plus possible discs.
Image detail added by the user (10 Dec, 22:10): the circles are rings - white inside and outside, drawn with a fairly heavy line, like
circular bullet points. Reading (framing): the structure lives on the boundary (holographic; inside and outside look alike from the
sheet); the heavy line = a wall/horizon of finite thickness that can carry ledger cells. Equal rings in honeycomb packing touch six
neighbours at single points and cover pi/(2 sqrt 3) = 90.7% of the plane - 9.3% left as gaps (no percolation: the testable
"near-packed" case of v293). Candidate distinctive signature (NOT yet computed or registered): six grazing collisions in one plane,
60 deg apart - for a central observer, six discs along one great circle; projection for off-centre observers and any link to the
known planar CMB anomalies (v258) must be pre-registered before computing.

## v294 (pre-registered, code/sixring_predeclared.md, SHA on file; code/sixring.py, sixring.json): six-contact sky pattern - PARTIAL
Model: six grazing collisions in one plane leave six collision boundaries (hyperbolic planes at distance delta from our bubble's
centre, 60 deg apart); an observer sees a disc where a boundary crosses their last-scattering sphere (radius 0.134 curvature radii
for Omega_k 0.0018; 0.070 for 0.0005).
- S1: a CENTRAL observer sees all six, centred on one great circle 60 deg apart, if delta < 0.134 - disc radii 13-81 deg (large).
- S2: for observers spread through the interior, P(>= 3 discs | >= 1) = 0.11 within 1 curvature radius, 0.04 within 2, 0.01 within 3,
  -> 0 for a typical observer in the infinite interior. Passes the bar as worded only at radius 1: NOT distinctive for typical observers.
- S3: the six-fold pattern has NO octopole at all and a purely axial quadrupole (symmetry; numerically 6e-9 vs 0.03) - it cannot
  produce the observed planar quadrupole/octopole alignment. (FAIL as worded - I expected an axial octopole and missed that the
  mirror symmetry removes it; the conclusion is stronger.) Its own signature is a hexagonal l = 6 pattern (82% in m = +-6).
- S4: six detectable discs exceed WMAP's N < 4 (95%): a central observer's discs must be faint.
Pause and analyse.
- Diagnosis: the ring of six is a real geometric consequence of the image, but in an infinite open interior almost every observer is
  far from the centre and sees at most one collision; only near-central observers would see the hexagon.
- Possible fixes: none principled - placing us near the centre is a fine-tuning (anti-Copernican).
- Questions for you: none blocking.
- Decision: recorded - the honeycomb image is allowed; its distinctive hexagon is visible only near the bubble centre; no CMB anomaly
  link. Thread complete at paper level.
Image detail added by the user (10 Dec, 22:24): the 3D bubble keeps expanding but the 2D circles never change - only new ones are
moved into place from the bottom; low-res objects and people appear made of 3D triangles before being fully resolved.
Reading (framing, no principle adopted): (1) fixed circle around an ever-growing interior = a de Sitter horizon (constant radius
c/H, fixed bit count) - the future of the adopted QCD dark energy (Hbar ~ 58 km/s/Mpc) and the fixed bubble budget (v215);
(2) new circles added in order = new horizons (black-hole drains seeding child regions), the sheet's order = its time;
(3) triangles before resolution = Gyre's causal-triangle action on random events (v240-v243: smooth Maxwell only on average,
converging as 1/T^2), cf. Causal Dynamical Triangulations. Candidate test (not registered): if the grain density / smoothing length
changed with cosmic time ("resolution improves"), high-redshift image sharpness and photon timing bound the rate (spacetime-foam
image-blurring tests already excluded the old soup's holographic foam, C15).
Image detail added by the user (10 Dec, 22:29): from the moment an observer enters the bubble, events inside run in fast forward
until objects and people reach full resolution, then time slows to normal speed; during resolution the outlines of things are
fluctuating wavelike patterns of many colours.
Reading (framing): the expansion rate inside a new bubble starts huge and falls (curvature -> inflation -> radiation -> matter ->
today's slow H0) - "fast forward then normal"; inflation's quantum fluctuations at all wavelengths ("many colours") freeze into
classical ripples on leaving the horizon ("resolution"), later grown by gravity into structure. Consistent, no new number.
Gap it points at: V5 has no inflation sector, yet the snowglobe (open curvature near observable -> near-minimal e-folds), B2 route B
(reheating > ~1e10 GeV) and the twist scale (f < 7e15 GeV) all constrain one. A joint consistency test is owed.

## v295 (pre-registered, code/inflsector_predeclared.md, SHA on file; code/inflsector.py, inflsector.json): inflation sector - CONSISTENT
One inflation phase inside our bubble, checked against Gyre's demands:
- J1: open curvature at the hint (Omega_k 0.0018) needs inflation to last only 3.2 e-folds beyond the minimum (4.6 at the 1e-4
  detection floor) - the snowglobe's tuning, recorded.
- J2 PASS: route B's reheating (>= 5e10 GeV) needs H_I >= 3.5e3 GeV (instant reheating), far below the data ceiling 4.7e13 GeV (r < 0.036).
  Implied minimum r ~ 2e-22: no failable lower bound on primordial gravitational waves.
- J3 PASS: the twist field survives inflation if f > H_I/(2 pi) (no wrapping; binding) - the SPT-3G anisotropic-rotation limit
  (A_CB < 0.027) is weaker (alpha/4pi suppression). At the r ceiling f must exceed 7.5e12 GeV; the allowed window up to 7e15 stays open.
- J4: no detectable r contradicts Gyre. Conditional only: if LiteBIRD/CMB-S4 detect r, the twist scale must exceed H_I/(2 pi)
  (1.2e12 GeV at r = 1e-3; 3.9e12 at 0.01; 7.5e12 at 0.036).
Decision: inflation sector allowed and unconstrained by Gyre beyond that conditional; V5 still has no inflaton of its own (borrowed,
open-inflation class: barrier tunnelling then slow roll).
Image detail added by the user (10 Dec, 22:39): during the resolution phase there seem to be bright circular lights in the northern
and possibly southern hemispheres, on the diameter along a central axis; they fade once things reach full resolution.
Reading (framing): an AXIAL (m = 0) pattern - two polar discs - present early and decaying. Candidates: (1) the slip wall's axial CMB
imprint (v258; does not explain the planar anomalies); (2) an axis inherited from a SPINNING parent black hole (snowglobe origin;
Poplawski-type rotating-black-hole universes; contested galaxy-spin-asymmetry claims). An inherited axis means anisotropic expansion
(shear/vorticity), which decays as the universe expands - strong early, fading later, as in the image. Kill test available: CMB
isotropy limits on shear and vorticity (Saadeh et al. 2016) are very tight. Hypothesis only (not adopted): the parent's spin sense
could pick the twist-slip sense that fixes both the matter excess and the CMB rotation sign (v287) - only if the axis survives isotropy.

## v296 (pre-registered, code/parentspin_predeclared.md, SHA on file; code/parentspin.py, parentspin.json): spinning-parent axis - ALLOWED, UNTESTABLE
- A1: an axis inherited at full strength ((sigma/H) = parent spin a* = 0.1-1 when our bubble starts) is diluted by the ~53-65 e-folds of
  inflation (e^{-3N}) and by later expansion: today's shear (sigma/H)_0 ~ 1e-95 to 1e-115 vs the Planck limit 4.7e-11 (Saadeh et al.
  2016). Not excluded - and undetectable by 80+ orders of magnitude. The image's polar lights "fading at full resolution" is exactly
  inflation's no-hair erasure; it leaves nothing to observe.
- A2 (symmetry): the slip sense (sign of thetadot) is parity-odd and time-even. A spin J alone cannot make such a quantity; the
  infall helicity J.v can. So a parent could set the slip sense only through how matter fell in along its spin - and that sign is random
  from parent to parent: no prediction of the sign.
Decision: recorded - inherited axis allowed but erased; the v287 sign rule stays tied to same-sense slips, not to a parent's spin.

## v297 (pre-registered, code/resolution_predeclared.md, SHA on file; code/resolution.py, resolution.json): "resolution over time" - CONSISTENT, frozen since BBN
Photon timing and image blurring do not constrain Gyre (its light operator is frame independent). But Gyre ties its "resolution" to
two constants: grain spacing l sets G (G ~ l^2, branch H) and the smoothing length sets alpha (alpha ~ (l/l_k)^12).
- T1: lunar laser ranging (Gdot/G = (7.1 +- 7.6)e-14 /yr) and BBN (G_BBN/G0 = 0.99 +0.06/-0.05) allow a power-law drift index
  |n| < 1.5e-3: the grain spacing changed by < 3% since BBN, < 1.1% since recombination, < 0.1% since z = 1.
- T2: ESPRESSO (dalpha/alpha = 1.3 +- 1.4 ppm at z = 1.15) and atomic clocks (alphadot/alpha = (-1.6 +- 2.3)e-17 /yr) allow
  |n - m| < 7.4e-8: the grain/smoothing ratio changed by < 5e-8 since z = 1 and < 5e-7 since recombination (beta fixed).
- T3: the image's "low resolution sharpening into the everyday world" is allowed only if it finished before BBN - i.e. during the
  bubble's formation and inflation (v295), not in the universe we observe.
- T4 (conditional, Gyre-specific): if the grain spacing drifts with the smoothing length fixed, alpha and G must drift together with
  dalpha/alpha = 6 dG/G. Recorded only.
Image detail added by the user (10 Dec, 22:53): in the almost-full-resolution stage everything in the bubble shimmers or waves within
one field of energy; objects are just the parts that are assigned colour.
Reading (framing): quantum field theory's picture - one field filling space, vacuum fluctuations everywhere ("shimmer"), objects as
regions carrying energy and labels ("assigned colour") - and the original soup / V2 one-field idea (light as the twist of the same
field whose knots are baryons). V5 has split this (light from grain links, baryons from a Skyrme field, leptons and QCD separate),
each split forced by data (v188, v190, v193). Candidate quick kill test (not registered): light built from the baryon field would be
screened at the pion scale (~1.4 fm), i.e. a massive photon - unless something protects it.

## v298 (pre-registered, code/onefield_predeclared.md, SHA on file; code/onefield.py, onefield.json): one field for light and baryons - FAILED
V2's unification (light = Ranada field of the Hopf projection of the baryon/Skyrme field) checked against data:
- K1 FAIL: the field's ripples are pions, so light built from them is screened within ~0.7 fm - an effective photon mass ~280 MeV
  vs the limit 1e-18 eV (2.8e26 x).
- K2 FAIL: even with massless pions, a knot's light field falls as r^-5.9 (computed; expected r^-6), not Coulomb's r^-2.
- K3 FAIL: light built quadratically from another field cannot superpose linearly.
Pause and analyse.
- Diagnosis: a field whose quanta are massive pions, or whose light is a composite of its ripples, cannot be Maxwell's light. This is
  why V3-V5 build light separately, from angle links on the grains (massless, linear, Coulombic - v235-v243).
- What survives of the image: "one shimmering field" = ONE SUBSTRATE (the grains), whose different collective modes are light
  (angle links) and matter (knots / borrowed fields) - not one continuum field. Objects as "coloured" regions = modes carrying labels.
- Decision: V2's one-field light excluded; no principle adopted.
Image detail added by the user (10 Dec, 23:03): "maybe not a single field - more like infinite 2D possibilities converging at 3 points
constantly". Reading (framing): this is Gyre's light action (v240-v243) - a sum over causal triangles x < y < z of 2D holonomy loops,
weighted by P* = 1 - (9/5)xi + (7/10)xi^2 - (1/15)xi^3; every event sits in infinitely many triangles (v238), and smooth Maxwell light
appears only in the sum. A field strength needs a loop, and the smallest loop has three points. Echoes: Feynman's sum over histories;
lattice plaquettes. Candidate direction (not registered): "one triangle rule for everything" - can one weight on the same grains give
both Maxwell light and Einstein gravity? Prior art: the Benincasa-Dowker causal-set gravity action (interval counts with a cubic-times-
e^-xi kernel); warning: v240 found the BD weight diverges for light.
User idea (10 Dec, 23:08): everything is fed from the same 2D information running infinite possibilities at once; things move freely
because one possibility is chosen, but since everything connects back to the 2D information, an action ripples to everything else -
perhaps explaining action and reaction. Reading (framing): action-reaction = momentum conservation = Noether's theorem from a UNIFORM
substrate (Gyre's grains are statistically homogeneous and frame independent, v238d); the "ripple" is the field carrying momentum at
<= c (fixes apparent third-law failures between moving charges); "one possibility chosen" = stationary-phase classical path in the sum
over histories (inertia). Cautions: butterfly effect = sensitivity, not balance; no signalling faster than light; the ledger keeps
entanglement bookkeeping (v229), it pushes nothing. Candidate test (not registered): random grains conserve momentum only on average ->
causal-set "swerves" (Lorentz-invariant momentum diffusion); bound Gyre's rate at ~1 grain per Planck 4-volume against existing limits.

## v299 (pre-registered, code/swerves_predeclared.md, SHA on file; code/swerves.py, swerves.json): swerves - PASS, smoothing window narrowed
Random grains conserve momentum only on average, so particles get tiny random kicks ("swerves", Lorentz-invariant momentum diffusion
with constant k). Relic neutrinos must stay cold: k < 1e-61 GeV^3 (Kaloper & Mattingly 2006).
- K1: point particles hopping grain to grain are excluded by 1e59-1e118 (k ~ m^2 m_P or m_P^3) - as known for naive swerves.
- K2 PASS: Gyre's particles are fields smoothed over l_k; kicks average down as N^-0.47 (v260). Then k = 2.7e-20 GeV^3 at
  l_k = 1e-31 m (excluded) but 2e-77 GeV^3 at 1e-19 m (fine). The bound needs l_k >= 5e-23 m (1.3e-23 m with a pure 1/sqrt N fall-off).
Result: the smoothing-length window narrows from 1e-31 - 1e-19 m (12 decades) to ~5e-23 - 1e-19 m (3.3 decades). The user's
"everything connected through one substrate" thus has a measurable cost, and the data already pin the substrate's smoothing scale.

## v300 (pre-registered, code/onerule_predeclared.md, SHA on file; code/onerule.py, onerule.json): one triangle rule - FAILED as graded
Question (from the user's "infinite 2D possibilities converging at 3 points"): can ONE weight on the grains give both Maxwell light
(triangle sums) and Einstein gravity (Benincasa-Dowker pair sums)?
- U1 PASS: both weights follow ONE rule - cancel three divergences, sum c_k Gamma(k + s) = 0 at three consecutive half-steps - on
  different measures: gravity (BD) at s = 1/2, 1, 3/2; light (P*) at s = 2, 5/2, 3. The triangle's middle event shifts the rule by 3/2.
- U2 FAIL (expected): no single cubic satisfies both (residual 0.37).
- U3 FAIL: the unique degree-6 weight Q = 1 - 27 xi + 77.5 xi^2 - 62.83 xi^3 + 19 xi^4 - 2.27 xi^5 + 0.0889 xi^6 cancels all six
  divergences, keeps gravity's sign (1/20 of BD's strength) but FLIPS light's sign (-10 x P*). Exact rational ratios.
Pause and analyse.
- Diagnosis: a shared weight must satisfy both cancellation sets; the extra freedom costs light its sign. Light and gravity still carry
  separate couplings, so the flip could be absorbed by reversing the light-link coupling beta - whether that stays healthy (bounded
  energy) was not checked, and it would change v261's alpha = 12.5 eps^3 / beta to -1.25 eps^3 / beta.
- Possible fixes: (a) check a reversed beta's stability (one variant); (b) accept "one RULE, two weights" - the same divergence-
  cancelling principle on each object's own measure - as the honest unification.
- Questions for you: try (a), or record (b)?
- Decision (pending): literal one-weight unification fails as graded; "one rule, shifted by the triangle's middle event" recorded.

## v301 (pre-registered, code/qweight_predeclared.md, SHA on file; code/qweight.py, qweight.json): one weight for light AND gravity - VIABLE at toy level
Clarified first: with P* healthy light already needs a negative overall coupling (v241b); Q's light term is -10 x P*'s, so with Q the
healthy sign needs a positive coupling. v300's "flip" is a convention; light and gravity keep separate couplings.
- W1 (fails as worded, truncation): S0_Q / S0_P* = -9.999989 (bar 1e-6 relative; P* itself sits 1.2e-6 from 10/pi at delta 1e-4).
- W2 PASS: massless photon - the wave term grows by a constant 147.83 -> 147.85 per decade (log running only; second difference 0.013);
  the log correction per unit Maxwell strength is ~2x P*'s.
- W3 PASS: single-sprinkling noise ~26x P*'s; the smoothing length's lower edge moves from 5.1e-23 m to 1.2e-22 m (window to 1e-19 m open).
Meaning: ONE weight Q (cancelling all six divergences) can give both Maxwell light (healthy with positive coupling, massless) and the
Benincasa-Dowker gravity structure (same sign, 1/20 strength - proxy only). The user's "one triangle rule" is viable at toy level.
Not adopted (moratorium): it predicts nothing new observable - alpha's formula becomes alpha = -1.25 eps^3 / beta (beta > 0) and the
smoothing window shifts to ~1.2e-22 - 1e-19 m. Gravity's curvature (R) term with Q is not yet checked.

## v302 (pre-registered, code/qcurv_predeclared.md, SHA on file; code/qcurv.py, qcurv.json): Q's curvature term - PASS; thread complete
Generalized causal-set d'Alembertians (Aslanbeigi, Saravani & Sorkin 2014) are fixed by (i) sum c_n Gamma(n + (k+1)/2) = 0, k = 0, 1, 2,
(ii) a free local term, (iii) the Box normalization sum c_n Gamma(n+3/2) psi(n+3/2) - exactly v300's G proxy; every member gives
Box - R/2 in curved spacetime (Belenchia 2015, universal -1/2).
- Check: BD reproduces its known normalization lambda = 4/sqrt 6 = 1.633 and local term -4/sqrt 6.
- C1 PASS: Q meets (i) to 1e-38. C2 PASS: Q's rescaling lambda = 32.66 (= 20 x BD's) is positive; local term a = -6.53.
Result: Q (rescaled) is a generalized causal-set d'Alembertian, so its gravity term is Box - R/2 with BD's sign: B(1) = -R/2 gives
the Einstein-Hilbert action. With v301 (massless, healthy Maxwell light), ONE weight on the grains - one triangle rule - gives both
light and Einstein gravity at toy level. The user's image ("infinite 2D possibilities converging at 3 points") is realised: light from
triangles, gravity from pairs, one shared weight Q = 1 - 27 xi + 77.5 xi^2 - 62.83 xi^3 + 19 xi^4 - 2.27 xi^5 + 0.0889 xi^6.
Status: viable, NOT adopted (moratorium - no new observable; couplings stay separate). Adopting it is a fork for the user.

## v303 (pre-registered, code/tiedq_predeclared.md, SHA on file; code/tiedq.py, tiedq.json): one tied coupling on Q - FAIL (hierarchy)
Tie light's and gravity's couplings: S = kappa [pair sum + triangle sum], both with Q. Then l_k = l_P sqrt(eps / (alpha lambda_Q C_L)),
lambda_Q 32.66, C_L 0.0318, eps <= 1.
- T1 PASS: both terms want kappa > 0 (conventions of BD and v301).
- T2 FAIL: l_k <= 11.5 l_P = 1.9e-34 m, 11.8 orders below the allowed smoothing window (1.2e-22 - 1e-19 m), far outside the
  x1000 slack. Read the other way: with l_k in the window, alpha would be 1.7e-26 (light 1e24 x too weak against gravity), or the
  kernel would need eps = 4e23 (finer than the grains: meaningless).
Reading: this is the hierarchy problem in Gyre form - one coupling cannot serve light and gravity. The separate-couplings status of
v301-v302 stands; the one-weight rule stays a shape-only option (no alpha-G link). Escape routes not tested: induced/renormalised G
(Sakharov), light on the ledger rather than the bulk, different smoothing scales for pairs and triangles.

## v304 (pre-registered, code/twoscale_predeclared.md, SHA on file; code/twoscale.py, twoscale.json): two smoothing scales - PASS as worded, no new number
One coupling, one weight Q, but pairs (gravity) smoothed at l_g and triangles (light) at l_L: l^4 = A l_L^12 / l_g^6.
- E PASS: allowed, but only if gravity is smoothed much COARSER than light (l_g >= 1e-18 m at l_L = 1.2e-22 m).
- D2 PASS (conditional): with grains at the ledger spacing 2.096 l_P (C22; an assumption), l_g = (A l_L^12 / l^4)^(1/6), proportional to
  l_L^2: l_g = 2.4e-10 m (l_L at 1.2e-22 m) to 52 micrometres (Eot-Wash edge, l_L = 5.6e-20 m). The light window narrows to
  1.2e-22 - 5.6e-20 m.
Reading: the alpha-G mismatch can be absorbed, but not explained: alpha is traded for the free scale l_L, and the hierarchy reappears
as tiny kernel fractions (eps_L ~ 1e-51 - 1e-61, eps_g ~ 1e-100 - 1e-123). No number is predicted. Testable only in principle: gravity
departs from Newton below l_g (an Angstrom to 52 micrometres), linked to light's smoothing by l_g ~ l_L^2 / l_P.

## v305 (pre-registered, code/ledgerz_predeclared.md, SHA on file; code/ledgerz.py, ledgerz.json): ledger sets alpha? - FAIL
Membrane paradigm: a horizon is a resistive sheet of Z0 = 376.7 ohm = 2 alpha h/e^2. Read the ledger (honeycomb of three-state grains) as
a quantum conductor with n Landauer channels per link: alpha_pred = c_net/(2n).
- H0 PASS: honeycomb sheet resistance = sqrt 3 x link resistance (1.7320508, exact to 1e-12 at 40-160 cells).
- H1 FAIL: 1/alpha_pred = 1.15 (n = 1), 2.31 (n = 2), 3.46 (n = 3) vs 105.9 - 137 (factor 2 allowed): off by 30-120x. Matching needs
  92 - 119 channels per link; no ledger number comes close (largest natural one, 4 pi = 12.6).
Reading: the same miss as v201 (natural numbers give 1/alpha ~ 1 - 12). The ledger does not set light's strength. With routes (b) and
(c) done (v304, v305) and induced alpha already failed (v262), alpha stays an input and the one-weight rule stays shape-only.

## One-triangle-rule / alpha-G thread CLOSED (user, 11 Dec 2026 00:27)
Recorded: the one-weight rule (Q) is SHAPE-ONLY - it gives the form of Maxwell light and Einstein gravity, not their strengths (v300-v302).
Alpha and G are inputs (v303 tied coupling fails by 11.8 orders; v304 two scales predict nothing; v305 ledger conductor fails 30-120x).
Smoothing window: 1.2e-22 - 1e-19 m (5.6e-20 m upper edge under v304's ledger-spacing assumption). CORE_MODEL updated.

## v314 (pre-registered, code/staticcmb_predeclared.md, SHA on file; code/staticcmb.py, staticcmb.json): how loud is the static? - PASS, window narrowed, new target
Picture (user, 11 Dec 15:48): Gyre's grains are 4D "spacetime static" - a random speckle of events with no grid. Test: photons crossing
the universe get tiny random energy kicks from the static (fractional kick N^-0.47 per smoothing time, as v299), smearing the CMB's
blackbody (COBE/FIRAS: deviations < 5e-5 of peak).
- C1 PASS: the static is allowed if the smoothing length is >= 1.18e-21 m (FIRAS allows a log-normal energy smear s <= 0.0029). The
  window narrows ~10x at the bottom: 1.2e-22 -> 1.18e-21 m (to 1e-19 m). At the old edge the CMB would be smeared by 66% - excluded.
  (With a pure 1/sqrt N fall-off: 2.6e-22 m.)
- C2 PREDICTION: a PIXIE-class spectrometer (1000x FIRAS) would see the static as a CMB spectral smear if the smoothing length is
  1.2e-21 - 5.0e-21 m: one third of the remaining window (in log) becomes testable.
- C3 cross-check: Gyre's equivalent energy-diffusion constant at the edge, 1.0e-45 kg m^2 s^-3, is 30x below Dowker-Philpott-Sorkin's
  CMB bound (3e-44); same physics, stricter shape criterion here.
Reading: the CMB is a more sensitive "static meter" than relic neutrinos. Gyre's static is not seen yet, and a future CMB spectrometer
could see it in a third of the allowed range. Smoothing window now 1.18e-21 - 1e-19 m.

## v318 (pre-registered, code/staticpol_predeclared.md, SHA on file; code/staticpol.py, staticpol.json): static vs CMB polarization - FAIL to narrow (as expected)
Polarization-angle kicks of the same size as v314's energy kicks depolarize CMB light by exp(-2 s^2).
- P1: the polarization bound (mu < 0.024, Contaldi-Dowker-Philpott 2010) allows smoothing lengths down to 2.6e-22 m - looser than the
  spectral edge (1.18e-21 m). At the spectral edge mu = 1.6e-5, ~1,500x under the bound. Polarization does not narrow the window.
- P2: even a 1e-3 depolarization limit (optimistic future) reaches only 5.0e-22 m - outside the allowed window. Polarization can never
  see Gyre's static if the spectrum does not.
- Signature (reported): Gyre's depolarization is frequency-independent (Contaldi et al.'s model scales as 1/nu).
Reading: the CMB SPECTRUM is the sharper static meter; prediction 8 stays as written (PIXIE-class, 1.2e-21 - 5.0e-21 m).
