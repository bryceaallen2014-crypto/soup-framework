# Scope: an ice rule / Gauss law on random SPACETIME events (10 Dec 2026, literature, no test)
Context: v235-v237 built charges and light on random points in SPACE; v238d showed the averaged light operator on random EVENTS is
Lorentz invariant. Missing: the charge structure (compact links, ice rule, Gauss law) on events, where there are no time slices.

## What exists
- Sverdlov (2008, arXiv:0807.2066): SU(n) gauge fields on a causal set via holonomies on causally related pairs.
- Sverdlov (2018, arXiv:1805.08064): Maxwell Lagrangian living on causal-set edges (links). Holonomies are real numbers (not compact),
  no Gauss law or charge structure, and the author admits residual frame dependence removed by an artificial coefficient tuning.
- Random-lattice gauge theory (Christ-Friedberg-Lee 1982): Wilson action on triangles of a random lattice - but in Euclidean
  space, so it says nothing about boosts.
- Known obstruction (Dowker-Henson-Sorkin; Bombelli-Henson-Sorkin 2006 theorem): Lorentz-invariant discreteness forces every event to
  have INFINITELY many nearest links. Not found anywhere: a compact (angle-valued) gauge theory, ice rule or Gauss law on a causal set.

## Consequences for the Gyre model
1. A per-event ice rule like v236 ("net flow over the event's links = 0") is ill-defined: each event has infinitely many links.
   Ways round it: (a) sparse integer currents - flows nonzero on finitely many links per event, i.e. charged worldlines as chains;
   (b) do not impose Gauss's law by hand at all.
2. Route (b) is the covariant one and looks right: in a path integral, Gauss's law and charge conservation are not extra rules -
   they FOLLOW from gauge invariance of the action. The ice rule of v236 is the Hamiltonian (time-sliced) face of a compact U(1)
   gauge theory. So the event version of the ice rule = a gauge-invariant action for compact link angles on the causal set.
   Charge quantization then comes from compactness (as v235 G4 showed for monopoles), not from slices.
3. The open technical problem becomes sharp: an order-only, gauge-invariant "plaquette" action whose average is Maxwell's.
   Natural candidate: sum over causal triangles x < y < z of w(counts) (1 - cos Phi_xyz), Phi = holonomy x->y->z minus x->z.
   For a constant field, the triangle flux is Phi = (1/2) F_mn u^m w^n; averaged over a Lorentz-invariant sprinkling the result can
   only be a F_mn F^mn + b F_mn F~^mn. A parity-symmetric sprinkling gives b = 0 - so the theta-slip behind 0.209 deg cannot come
   from the grains' average and must be the global slip (A') already assumed. Good: consistent.
   The danger is the same as for light: the average runs over the infinite hyperboloid of near-null triangles and may diverge.
   For the scalar this is cured by Benincasa-Dowker's alternating-sign count weights; whether a triangle analogue cures it for
   the gauge field is UNKNOWN and is the test to run.

## Proposed next test (to pre-register as v240)
Exact Poisson average (v238d technique) of a BD-type triangle action for a constant field F: does it (T1) converge with
damping -> 0, (T2) depend only on the invariants (same for a purely electric field and its boosted versions), and (T3) give the
Maxwell sign and E^2 - B^2 structure (electric and magnetic fields with opposite sign, equal size)?


## v240 (pre-registered, code/tri_predeclared.md): triangle action - FAILED (T2), T1 as predicted
Exact Poisson average, constant fields (code/tri.py, tri.json; grid-converged to 1e-13).
- T1 PASS: positive triangle weights diverge as the damping is removed, with electric and magnetic parts equal (ratio +1.003).
  A sum of positive squares can never average to Maxwell's E^2 - B^2; sign-changing weights are required.
- T2 FAIL: the scalar Benincasa-Dowker pattern (on the count between the triangle's ends) diverges too (x11, then x3.8 per halving),
  again with E/B ratio +1.004 - an energy-like E^2 + B^2 divergence tied to the frame of the damping.
Pause and analyse. Diagnosis: the divergence comes from whole triangles boosted toward the light cone, where the count between
x and z stays small whatever the boost; the scalar polynomial cancels the single-point boost divergence but not this two-leg one.
Possible fixes: (1) weights using all three counts n(x,y), n(y,z), n(x,z), e.g. a product of two BD kernels times a relative-boost
suppression; (2) derive the cancellation conditions (the coefficient of the divergent E^2 + B^2 term must vanish at each order) and
solve for a polynomial - a construction rather than a guess; (3) avoid an action for the gauge field entirely: sparse integer
currents (charged worldlines as chains) carry conservation without summing over infinitely many links.
Decision: (2) - derive, then test cold - rather than trying weights one by one.


## v241, v241b: a derived triangle weight gives Maxwell exactly (v241 failed numerically; v241b PASS)
Disclosure: v240's first grid missed jointly boosted triangles (angle sliver ~1e-10); corrected (tri2.py) - same verdict.
Derivation: integrate out the triangle's middle event; the average becomes a Benincasa-Dowker-type average of (F P)^2 with
kernel tau^6 W. Three moment conditions make it finite; with W = e^{-xi} P(xi) they give the unique cubic
   P*(xi) = 1 - (9/5) xi + (7/10) xi^2 - (1/15) xi^3   (the scalar BD cubic fails the first condition by exactly -1).
- v241 (tri3_predeclared.md) FAILED as graded: R0 confirmed the derivation's divergence structure (1 : 2 : 6 : 24 to 0.05%), but the
  8D grid could not resolve the 1e-12 cancellation.
- v241b (tri4_predeclared.md) PASSED: exact 1D Bessel form, 40 digits. Finite (0.008% change per decade of damping), electric/magnetic
  ratio -1 to 1e-10, converged; the BD cubic diverges as delta^-4 in the same form. Post hoc: the limit is exactly 10/pi (to 1e-10).
Meaning: compact link angles on random spacetime events with a gauge-invariant triangle action, weighted by a derived (not
fitted) function of the event count, average to Maxwell's action in every frame. With v236 (classical ice rule) and v238d (light
operator), the charge-and-light chain now has a relativistic average form. Gauss's law follows from the gauge invariance.
Sign: S ~ B^2 - E^2, so the coupling must be negative overall for the healthy sign (a convention choice, reported).
Still open: (1) realising P* as a weight on integer counts; (2) single-sprinkling noise for this action; (3) momentum-dependent
(non-constant) fields; (4) whether the same weights give charge quantization dynamically (compactness is built in).


## v242 (pre-registered, code/tricount_predeclared.md): the weight on integer counts, on real sprinklings - PASS
- I1: the integer-count weight g(n') (falling factorials, like Benincasa-Dowker's f(n)) reproduces P* exactly (1e-41).
- I2: 2000 sprinklings agree with the exact mean within 2.4 sigma (post hoc 6000 more: within 1.3 sigma).
- I3: with a sharp, finite region the exact mean approaches Maxwell (-/+10/pi, ratio -1) as 1/T^2: ratio -1.013 at depth 24.
- Reported: one sprinkling is ~20x noisier than the signal - the same single-universe problem as light (v239).
So the charge structure on random events is now fully order-only: count events, weight triangles by g(n'), sum (1 - cos holonomy).
Remaining for this thread: wave (momentum-dependent) response; noise scaling (as v239 for light).


## v243 (pre-registered, code/triwave_predeclared.md): wave response of the triangle action - FAILED as graded
5D quadrature (code/triwave.c, triwave.json). W0 pass (after a disclosed pre-grading fix: the diamond integral was split at its
kink; then the code matches the exact constant-field form to 2e-8). W3 pass (the BD control drifts 65%).
- W1 FAIL: with the derived weight the response still drifts 12%, 3%, 3.4% between damping 0.02 and 0.01 (w = 0.1, 0.2, 0.4).
- W2 FAIL: extrapolated w -> 0 value -4.36, 37% from -10/pi, pulled by the w = 0.1 point.
Pause and analyse. Diagnosis: two problems mixed. Numerical: the weight's terms are 1e5-1e7 each and must cancel to ~3; refining
the grid shifts them by 2e-6, i.e. ~0.05 on the answer, the same size as the drifts at w = 0.2, 0.4. Regime: at w = 0.1 the damping
is only 10x below the frequency, so the frequency is not yet the effective cut-off. Possible fixes: do the boost integral
analytically (it is a sum of exponentials over powers - exponential-integral functions) and evaluate at 30+ digits, with
damping 100-1000x below the frequency; or subtract the known divergent pieces analytically before integrating.
Suggestive, not graded: at w = 0.2 and 0.4 the response is -3.2 to -3.4, within ~5% of the Maxwell value -10/pi.
Decision: rebuild the calculation with analytic boost integration before drawing any physics conclusion.


## v243b (pre-registered, code/triwave2_predeclared.md): wave response by exact expansion - PASS
Expanding in the frequency: S(w) = S0 + w^2 S2 + ...  (code/triwave2.py, triwave2_lib.py, triwave2_one.py, triwave2.json)
- The triangle phase average is |T|^2 = 1 - (phi1^2 - phi1 phi2 + phi2^2)/18 + ... (checked to 1e-14 at 40 digits).
- S0 = -10/pi (reproduces v241b). S2 with the derived weight diverges ONLY logarithmically: -13.48, -20.87, -28.27, -35.66 for
  damping 1e-3 ... 1e-6, equal steps of -7.392 per decade (second differences 5e-5 of the step). The old weight diverges as delta^-6.
- At finite frequency the frequency replaces the damping, so S(w) = -10/pi + w^2 (3.21 ln w + B) + ...: a massless photon with
  Maxwell's strength, plus a mild log running - the same structure known for the scalar causal-set wave operator.
- Disclosure: a first 30-digit pass lost the two smallest dampings to the 1e30-1e36 cancellation; rerun at 80 digits.
Thread status: on random spacetime events, angle links + a derived, order-only triangle weight give, on average, Maxwell's
action for constant fields (v241b), on integer counts on real sprinklings (v242), and for waves to second order (v243b).
Remaining: single-sprinkling noise of the triangle action.


## v244 (pre-registered, code/trinoise_predeclared.md): single-universe noise of the triangle action - PASS (no kill)
Noise-to-signal ~ 1.8 eps^2.58 T^3.63 (code/trinoise.c, trinoise_analyse.py, trinoise.json). Wider smoothing helps (M1). Required
smoothing for clean fields: >= 1.8e-25 m (visible) and >= 3.0e-23 m (1 m radio) - below the 1e-19 m kill line and below light's own
requirement (v239), so light remains the binding constraint (~1e-20 m). The T-growth is steep because the test field is constant;
real waves are tempered by their phase average, so this is conservative.
THREAD COMPLETE (toy level): random spacetime events -> angle links -> derived order-only triangle weight -> on average exactly
Maxwell (constant fields v241b, integer counts on sprinklings v242, waves v243b), Gauss's law from gauge invariance, quantized charge
from compactness, light frame-independent (v238d), single-universe noise acceptable given a smoothing length ~1e-20 m (v239, v244).
