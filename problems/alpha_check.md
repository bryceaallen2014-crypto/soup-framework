# v201: fine-structure constant from a topological bare charge? (pre-registered, code/alpha_predeclared.md): FAIL
Target at the grain scale (Standard Model running): 1/alpha = 105.9.
- A1 Ranada topological charge: 1/alpha = 4 pi = 12.6. Off by 8.4x. FAIL.
- A2 self-dual (electric = magnetic) charge: 1/alpha ~ 2. Off by ~50x. FAIL.
- A3 "twist charge screened to 0.303": 0.303^2/(4 pi) = 1/136.9 is alpha itself, restated. Circular; no content. Withdrawn as a target.
Side note (not new): the same running gives 1/alpha_strong ~ 50.6 at the grain scale, matching the ~1/49 that R4 needs. That is the
   Standard Model reproducing the QCD scale, consistent with C17, not a gyre result.
Conclusion: no natural topological number gives alpha. In the gyre, as in the Standard Model, alpha is an input. The open problem now
   reads: why 1/alpha ~ 106 at the grain scale (and 1/alpha_strong ~ 50, 1/alpha_weak ~ 49)? These three are close but do not meet
   (the known non-unification), which any gyre answer must also explain.


## v261 (pre-registered, code/alpha2_predeclared.md, SHA on file): natural link coupling + derived triangle action - FAIL
(code/alpha2.py, alpha2.json)
- Clarification: v243b's "log running" is in the w^2 term - a higher-derivative correction of size (l_k/lambda)^2 ln(lambda/l_k),
  not a running of the charge. It does not fix alpha.
- A0 PASS: the derived triangle action's stiffness per unit 4-volume is exactly sigma = (10/pi)(0.1/eps)^3 = 1/(100 pi eps^3)
  (checked at eps 0.05, 0.1, 0.2 to 1e-8). With the Wilson convention S = beta sum W (1 - cos Phi):
      alpha = 12.5 eps^3 / beta,   eps = (grain / l_k)^4.
- A1 FAIL: every natural coupling (beta = 1/(4 pi), 1/(2 pi), 1, Wilson critical 1.0111, 2 pi, 4 pi) reproduces 1/alpha ~ 105.7 only
  with l_k = 1.5 - 2.2 grains (~5e-35 - 7.6e-35 m). v260 needs l_k >= ~1e-31 m for clean light. Incompatible.
- A2: l_k in the allowed range needs beta ~ 3e-39 (at 1e-31 m) down to ~4e-183 (at 1e-19 m). Reason: the stiffness grows as
  (l_k/grain)^12 - a smoothing cell holds an enormous number of weighted triangles - so the bare coupling must be tuned against it.
- A3 (not graded): the gauge field's own noise (v244 law, v260 exponent assumed) needs l_k >= 2.5e-29 m for 1 m waves - also far
  above 2 grains, so the conflict does not depend on using the scalar operator as the proxy for light.

Pause and analyse.
- Diagnosis: alpha is set by a ratio of two unknowns (beta and l_k), and the two physical requirements pull apart: clean light wants
  a large smoothing cell; a natural coupling wants a tiny one. Renormalizing beta per smoothing cell (beta = beta0 eps^3) only moves
  the problem: then alpha = 12.5 / beta0 and a natural beta0 gives 1/alpha ~ 0.1 - 12, v201's miss again.
- Possible fixes: (1) induced coupling - no bare Maxwell term at all (beta -> 0); the photon's stiffness comes entirely from charged
  matter fluctuations (Sakharov/Zeldovich-style), so alpha would follow from the particle content and ln(1/l_k). (2) a dynamical
  principle that sets beta (e.g. the vacuum sitting at a phase boundary of the link model - but the Wilson critical point is already
  in A1 and fails). (3) accept alpha as an input, as in the Standard Model.
- Questions for you: none needed now; fix (1) is the one live idea and is testable with known running.
- Decision: record alpha as an input with the explicit relation alpha = 12.5 eps^3 / beta. Next in this thread: the induced-coupling
  check (1) - does Standard Model matter alone, with stiffness starting at zero at l_k, give 1/137 for any l_k in the allowed range?
