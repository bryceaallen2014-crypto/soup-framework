# What dark energy is in Gyre: an interpretation (recorded 10 Dec 2026; not a test, no new prediction yet)

## Statement
Expansion is space emerging to balance the 2D ledger (horizon degrees of freedom) against the 3D bulk; dark energy is the approach to
that balance; Lambda is the CAPACITY of our patch of the 2D sea - the number of ledger cells our bubble's horizon holds at equilibrium
(about 1e122).

## Basis
- Padmanabhan 2012 (arXiv:1206.4916), "emergence of cosmic space": dV/dt = L_P^2 (N_sur - N_bulk). A de Sitter universe satisfies
  holographic equipartition N_sur = N_bulk; the mismatch drives accelerated expansion. Substituting rho = -p recovers the standard
  Friedmann equation (flat case), so it agrees with every fit in this project by construction.
- Matches the framework's earliest idea (expansion as information processing; areas/information-universe idea, 4 Dec).
- Explains why black-hole versions failed (v253, v254): the cosmic horizon holds ~2.6e122 k against ~3e104 k for all black holes
  (Egan & Lineweaver 2010) - the 3D -> 2D process that sets dark energy is at the cosmic horizon (each observer's "glass"), not at the
  black-hole pores.
- Three-layer picture: the capacity could be inherited from the parent black hole; v227 found ~1e122 cells corresponds to a parent of
  ~1e22 solar masses - an identity, not a prediction.

## Honest status
An interpretation consistent with all data, not a derivation. It does not explain the value 1e122, and in a flat universe it predicts
nothing beyond standard cosmology. Gyre-specific deviations to look for: three-state ledger counting, open curvature (snowglobe),
information-only drain - any of these changing the balance law would give a testable dark-energy evolution.

## Closed routes (for the record)
Grain noise (v213, v216), horizon links (v217), everpresent Lambda (v220), vacuum step at a wall (v247), holographic dark energy tied
to the future horizon (v251), black holes as the source (v253 inconclusive, v254 failed). Lambda remains an input.


## v255 (pre-registered, code/balance_predeclared.md): can the ledger change the balance law detectably? - NO
- Three-state cells: a constant factor in the surface count, absorbed into G (measured locally): no change.
- Ledger discreteness (log corrections to the area law): changes H^2 by ~(H0 l_P/c)^2 = 1e-122 - undetectable.
- Open curvature: the balance law works in curved space with the areal volume and gives the standard equation with curvature - nothing new.
- Information-only drain: would add a term, but no Gyre rule fixes its size.
Conclusion: Planck-scale ledger structure cannot show up in today's expansion (suppressed by 1e-122). "Lambda = ledger capacity" stays an
interpretation; only a macroscopic rule (for example, for how fast information drains into children) could turn it into a test.


## v267 (pre-registered, code/cosminH_predeclared.md, SHA on file): CosMIn vs branch H - FAIL (tension between adopted pieces)
(code/cosminH.py, cosminH.json; earlier work: code/gravity/cosmin.py, left.py, bits - Dec 6, before branch H)
- The one existing route from the ledger to Lambda's VALUE is CosMIn (Padmanabhan & Padmanabhan): Lambda follows from the inflation
  scale if the cosmic information budget is fixed. Gyre's Dec 6 rule W1 sets the budget to one ledger cell's surface (mu = r^2 / l_P^2,
  mu = 1 = Padmanabhan's 4 pi). Allowed: 0.337 <= mu <= 1.042.
- Branch H (decided Dec 9) stores one trit per 4 ln 3 Planck areas on a honeycomb: mu = 1.269. That needs an inflation scale of
  9e21 GeV - 660,000 x above the B-mode limit, and above the Planck scale. Square or random packing of trits also fails (mu 1.10, 1.21).
- This was never re-checked when H was adopted (C22). It is the same exclusion Dec 6's X1 found for random trits.

Pause and analyse.
- Diagnosis: three-state cells carry more information per cell than the CosMIn budget allows; with a fixed ledger density (A/4) the
  cells are larger, the budget bigger, and the required inflation scale rises exponentially (V^1/4 ~ exp(6 pi^2 mu)).
- Possible fixes: (1) keep H; CosMIn is not Lambda's mechanism; Lambda stays an input (no change elsewhere). (2) keep CosMIn; revisit
  the LH1 fork toward bits / branch L (random/bit: mu 0.765, inflation ~1e9 GeV - but then X2 (plateau n_s fails) and X3 (thermal
  leptogenesis fails) come back). (3) a different budget rule - a new variant that must be justified before being tried.
- Questions for the user: LH1 was your decision. Which do you prefer - (1), (2), or have me look for a justified (3)?
- Decision pending the user. Until then: Lambda stays an input; branch H stands; the tension is recorded in CORE_MODEL V5.
- DECIDED (user, 10 Dec 2026 17:28, option 1): keep branch H. CosMIn is not Lambda's mechanism in Gyre; Lambda is an input. The
  ledger-capacity reading (~1e122 cells) stays an interpretation only. Lambda thread CLOSED (DE1, v251, v253-v255, v267).
