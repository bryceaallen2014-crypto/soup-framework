# R1: light in 3D from the gyre medium

## v231 (pre-registered, code/light3d_predeclared.md, SHA b44bb3af...; code/light3d.py): twist-only medium - PARTIAL (physics passes)
Model: a 3D medium whose energy depends only on the local twist (curl of the displacement), no compression stiffness - MacCullagh's
rotationally elastic medium (1839), the simplest mechanical form of "light is the twist of the medium". u_dot plays E, curl u plays B.
- E1 PASS: exactly two transverse modes, omega/k = c to 0.04% for k a <= 0.1 along 13 directions; polarisation transverse to 1e-16.
- E2 FAIL by the letter: the longitudinal frequency is analytically zero (D x D = 0) and came out 9e-10 c/a - the square root of
  double-precision noise (omega^2 ~ 1e-18). The registered tolerance (1e-10) was below what floating point allows. The physics (no
  propagating compression mode) is confirmed by E3.
- E3 PASS: on a 64^3 grid, a transverse pulse moves at 0.998 c along x and 0.999 c along (1,1,1); a compression pulse does not move
  (centroid shift 6e-6 of the transverse travel).
- E4 PASS (soup-specific): with grain spacing a = 2.096 l_P, the leading correction is quadratic, omega^2 = c^2 k^2 [1 - g (ka)^2/12],
  g = sum n_j^4 in [1/3, 1]. Photon speed then differs from c by (3/2)(E/E_QG2)^2 with E_QG2 = 1.65-2.86 E_Planck; LHAASO GRB 221009A
  requires > 6e-8 E_Planck (margin 2.8e7). No first-order term at all (consistent with the gyre's no-linear-LV prediction).
Disclosure: the first time-domain run had the force sign reversed (anti-restoring); fixed before E3 was judged; criteria unchanged.
Reading: a medium that resists twisting but not compressing carries exactly Maxwell light - two polarisations, one speed, no
longitudinal wave - and grain-scale structure at 2.1 Planck lengths is far below current reach. Prior art; the gyre's picture is
mechanically sound. Not shown: (1) why the medium has zero compression stiffness and is stable with it (MacCullagh/Kelvin "labile"
aether issue); (2) the same from the gyre's n-field (Ranada's construction is nonlinear); (3) charges and the value of alpha (R2, v201).


## v238 (pre-registered, code/stlight_predeclared.md, SHA on file): light on random SPACETIME events - FAILED as designed
Causal-set wave operator (Benincasa-Dowker, smeared, eps 0.05) on Poisson sprinklings of a past light cone; 4000 sprinklings at
depths 8 and 10 grain lengths (code/stlight.c, stlight_analyse.py, stlight.json).
- S1 FAIL: right sign, wrong sizes; the rest-frame wave gives 1.42 x m^2 at depth 8 and 0.64 x at depth 10.
- S2 FAIL: a wave moving at gamma = 10 gives 0.10 + 0.44i against 0.057 at rest (0.13 + 0.28i at depth 10).
- S3 PASS: a regular grid would shift by 55% at gamma = 10, so the test can tell frames apart.
Pause and analyse. Diagnosis: the answers change with the sprinkled depth, so the flat cut-off at fixed depth (which itself picks a
rest frame) dominates; fast-moving waves reach the cut-off along the light cone soonest. Noise per sprinkling (~0.6) is 15x the
signal (0.04), needing ~1e5 sprinklings. The operator's statistics are Lorentz invariant by construction; the test region was not.
So relativity is neither confirmed nor refuted. Possible fixes: (1) average over sprinklings exactly - the mean kernel depends only on
proper time, so E[B phi] becomes a 4D integral that can be pushed to large depth and checked for convergence and frame
independence; (2) boosted wave packets that die out before the cut-off in every frame tested; (3) brute force, 1e5+ sprinklings.
Decision: (1) first, pre-registered, since it isolates the mean response from noise and region.


## v238b-d: the exact average over random spacetime events - frame independent (v238d PASS after two graded failures)
- v238b (stmean_predeclared.md) FAILED as graded: soft damping e^{-delta t} replaced the sharp cut; numerics exact (1e-9), and the
  sharp-cut version reproduced v238's sprinkled numbers without noise (diagnosis confirmed). But at the smallest damping boosted
  waves still differed (24% at gamma = 10), halving with each halving of the damping.
- v238c (stmean2_predeclared.md) FAILED as graded: delta -> 0 limits agreed to < 0.5% in every frame, but one stability clause missed
  (1.34% > 1%) and the stated invariant had a sign error. Post hoc (not counted): correct sign agrees to 6e-7.
- v238d (stmean3_predeclared.md) PASSED at new, unseen parameters: every boosted response equals the rest-frame formula at the same
  complex invariant to 5e-7; limits agree across frames to < 0.5%; the response is a wave operator (1.12 m^2).
Meaning: averaged over random spacetime events, the order-only light operator depends only on the Lorentz invariant - relativity
holds for the average. Every frame dependence seen came from the rest-frame region or damping we imposed, which damps a wave of
boost gamma about gamma times harder. Still open: (1) per-sprinkling noise, 15x the signal at these settings, i.e. whether ONE random
universe carries clean light; (2) links, ice rule and Gauss law on events (the charge structure of v236 without time slices).


## v239 (pre-registered, code/stnoise_predeclared.md, SHA on file): single-universe noise - PARTIAL
One random universe is one sprinkling. Noise of the causal-set wave operator, 300 sprinklings per setting (code/stnoise.c,
stnoise_analyse.py, stnoise.json):
- N1 PASS: noise falls with smoothing as eps^1.45 (predicted 1.25 +- 0.25).
- N2 FAIL: noise grows with region size as T^0.48, not T^1 (my near-light-cone count was too pessimistic).
  Pause and analyse. Diagnosis: events hugging the light cone do not all add as independent unit-weight terms; growth is only
  about sqrt(T). Possible fixes: derive b analytically from the two-point statistics of n(x,y); extend T to see whether b keeps
  falling (b -> 0 would mean bounded noise). Decision: record; the consequence below uses the MEASURED law, so it does not depend
  on the failed guess.
- N3 (consequence): for noise below the wave's own term, the smoothing length must be at least 2.3e-23 m for visible light and
  1.2e-20 m for 1 m radio waves - below the 1e-19 m kill line, so no kill. Post hoc (not graded): it rises as lambda^0.43, so
  kilometre radio waves would need ~2e-19 m, at the edge of what colliders exclude. This is a concrete pressure point: the model's
  light must be smoothed over a scale between ~1e-20 and ~1e-19 m - a NEW length scale far above the grain, and testable.


## v259 (pre-registered, code/smooth_predeclared.md): the smoothing-length window - no Gyre scale fits; window tight
- Window: v239's law with LOFAR's 30 m waves needs l_k >= 5e-20 m; colliders cap it near 1e-19 m. Allowed: 5e-20 to 1e-19 m (factor 2).
  Kilometre waves received coherently from cosmological distances would close it (they would need 2.3e-19 m).
- None of 10 pre-listed Gyre or physical scales lands inside (closest: (l_P^3 R_H)^(1/4) = 2.8e-20 m, just below).
Pause and analyse. Diagnosis: the requirement is built on a per-event noise comparison and a power law extrapolated ~30 decades (whose
region-size exponent was already mispredicted in v239). Possible fixes: measure the noise of the operator's output smoothed over many
events (what a physical wave actually samples), and pin the noise exponents with larger runs. Decision: firm up the requirement first;
do not hunt for a mechanism for a window that may be an artifact.


## v260 (pre-registered, code/coarse_predeclared.md, SHA on file): coarse-grained noise - PASSED; v259 tension resolved
A real wave samples every event in a wavelength-sized region, so what matters is the operator's output averaged over that region.
One sprinkling covers an 8^4 block of base events (cone depth 6), 24 sprinklings, same operator as v239 (code/coarse.c,
coarse_analyse.py, coarse.json):
- G1 PASS: the window-averaged noise falls as N^-0.470 +- 0.012 (N = events averaged), nearly independent events (1/2).
- G2 PASS: boosted wave 0.486; wider smoothing (eps 0.1) 0.473 and 0.475.
- Direct check: over a 4096-event block the noise (0.010) is already a quarter of the wave's own term (0.04).
- G4 PASS: per-event noise 0.53 vs v239's 0.50.
- G3 (consequence): averaging over the ~(lambda/l_P)^4 events in a wavelength region, the required smoothing length falls to
  ~1e-31 m (8e-32 m for 30 m waves, 1.2e-31 m for 1 km) - a few thousand Planck lengths, 12 decades under the collider line.
  The tension would only come back if the exponent fell below ~0.03-0.05 at large scales.
Meaning: v259's tight window was an artifact of comparing one event's noise with one event's signal. The allowed range for l_k is
now ~1e-31 to 1e-19 m. Gyre's light is safe from collider bounds, and the smoothing length is no longer forced to a special value;
the open question becomes what sets it, not whether one exists. Post hoc (not graded): several v259 candidates now sit inside the
range (132 TeV knots 1.5e-21 m; mixed Planck-horizon lengths for b = 1/8 to 1/4), so the window does not single any out.
