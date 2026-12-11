# KN1: proton radius and Y-junction string tension from the knot stiffness (thread opened 10 Dec 2026)

## v288 (pre-registered, code/knotprobe_predeclared.md, SHA on file; code/knotprobe.py, knotprobe.json) - FAILED
Rule: Gyre's stiffness = the physical pion decay constant (f_pi = 92.1 MeV), m_pi = 138 MeV; the one free knot number e fitted to the
Delta-N splitting (e = 4.26); everything else predicted. Classical hedgehog + rigid rotor (Adkins-Nappi-Witten).
- T0 validation: massless ANW numbers reproduced to 0.5-1.1% (M_Delta missed the +-1% bar by 0.06%); the moment of inertia is
  cutoff-sensitive in the massless case (50.1-52.5 vs ANW 50.9). Physical (massive) runs are stable to 4 digits. Grades unaffected.
- P1 FAIL: proton charge radius 0.688 fm vs 0.8409 (-18%).  P2 FAIL: neutron r^2 -0.238 fm^2 vs -0.116 (sign right, 2x).
- P3 FAIL: nucleon mass 1.70 GeV (+81%) - the known Skyrme mass excess.
- P4 FAIL: Gyre's crease string as a tube of pion wall: sigma = 0.075 GeV^2 (sqrt 274 MeV) vs lattice 0.19 GeV^2 (0.39x). The S^3
  field has no topological line defects (pi_1 = 0), so a crease string is not protected anyway.
Pause and analyse.
- Diagnosis: with the physical stiffness the classical knot is too heavy (1.7 GeV) and too small (0.69 fm). The textbook Skyrme fit
  works only by lowering F_pi ~30% (129 vs 186 MeV) - an effective parameter, not the pion decay constant. Gyre identified its knot
  stiffness with f_pi; at the classical level that identification fails. The Y-junction has no field-theory support in the S^3 field.
- Possible fixes (none spent): (a) one-loop / Casimir corrections (literature: lower M_N by ~0.5-1 GeV, raise radii) - borrowed
  physics, would make the stiffness identification consistent, not predictive; (b) generalized Skyrme (sextic term, omega meson) -
  new terms, new parameters; (c) treat F_pi as an effective input - concedes the point.
- Questions for you: accept that the knot gives baryon structure only as a borrowed effective model (C16 consistent, not predictive),
  or spend a variant on (a)?
- Decision (pending the user): proton radius and string tension are NOT derived from the knot stiffness; the Y-junction stays an
  interpretation with no dynamical support.

## v289 (pre-registered, code/glueknot_predeclared.md, SHA on file; code/glueknot.py, glueknot.json): glueballs as knots - PARTIAL
Context (user question, 10 Dec): can Gyre help with the Yang-Mills mass gap? Answer recorded: no - the Clay problem asks for a rigorous
construction of continuum Yang-Mills plus a proof of the gap; Gyre has no non-abelian gauge theory of its own (QCD is borrowed), its
causal-set action is Lorentzian (no reflection positivity), and its abelian light is gapless by design. The knot picture
(Faddeev-Niemi: glueballs = knotted solitons) was tested instead as physics.
- G1 PASS, weak: the Q=2 / Q=1 knot energy ratio 1.634 matches the first excited scalar glueball ratio 1.720 to 5% - but the generic
  E ~ Q^(3/4) scaling gives 1.68, so this is not evidence for knots specifically.
- G2 FAIL: matched in plain energy order, knots run away from the spectrum (+14%, +48%, +66% for Q = 2, 3, 4).
- G3 FAIL: 2 ground knots below twice the gap vs 7 lattice glueballs.
Pause and analyse.
- Diagnosis: one classical knot per Hopf sector is too sparse; the glueball spectrum is dense (many J^PC at 1.4-2 x the gap). Knots
  could only compete with quantized excitations (spin and vibration bands), which would add parameters and choices.
- Possible fixes: quantize the Q=1 hopfion's rotational band (literature exists: Krusch & Speight) - a variant, with J^PC assignment
  rules to fix in advance.
- Questions for you: pursue the rotational band, or record "knots give the gap's scale order only" and stop?
- Decision (pending): no mass-gap or glueball-spectrum result from Gyre's knots.

## CLOSED (user, 11 Dec 2026 00:45)
KN1 closed: the Skyrme knot stays as BORROWED effective structure - consistent, not predictive. With the physical stiffness the
classical knot misses the proton (r_p 0.688 fm, M_N 1.70 GeV; v288); glueball reading weak (v289). Proton radius and Y-junction string
tension are not derived. Recorded lead (untested): one-loop/Casimir corrections to the knot.
