# v291 pre-registration (paper): a colour-horizon ledger with cells ~1/sigma - does it give any failable prediction?
Filed 10 Dec 2026 (21:08 CST) before computing. User chose option 2 after v290. Moratorium: the idea is adopted ONLY if it yields a
failable prediction that differs from standard QCD / thermal hadronization.

## Idea
String breaking = Unruh tunnelling through a colour horizon (Castorina-Kharzeev-Satz; v290 C4). Give that horizon a three-state
ledger like branch H, but with cell area c/sigma (QCD scale) instead of Planck area. Horizon radius 1/a, a = 2 pi T, T = sqrt(sigma/2 pi).

## Adoption criteria (all needed)
A1 no new fitted number: c must be fixed by an argument (analogy with branch H's S = A/4G cell rule), not chosen to match data;
A2 the prediction differs from standard QCD/hadronization by more than current measurement errors;
A3 checkable with existing or planned data.

## Candidates (computed in code/colourledger.py)
- L1 capacity: cells per colour horizon N = 4 pi (1/a)^2 / (c/sigma) = 2/c (sigma cancels). Information cap N ln 3 per break.
  Check A1: is there a branch-H-style rule fixing c? Expectation: no - the gravity rule uses 1/(4G); the colour horizon has no
  established entropy-per-area, so c is free -> A1 FAIL.
- L2 temperature: T = sqrt(sigma/2 pi) - identical to the borrowed C4. A2 FAIL by construction (no new content).
- L3 per-break information cap vs one-hadron-per-break of the standard string picture: with N ~ 2 (c ~ 1) the cap is ~2 ln 3 = 2.2
  nats, above the ~1-1.4 nats of a light q-qbar flavour choice (u, d, s with strangeness suppression). Expectation: no difference from
  the standard picture (A2 FAIL).
- L4 entanglement entropy in deep-inelastic scattering (Kharzeev-Levin; H1 data: hadron-multiplicity entropy grows like ln(gluon
  number) at small x). A fixed cap per horizon would cap entropy per region, but the number of horizons/breaks grows with energy, so
  no cap on the total. Expectation: no clean failable statement (A2/A3 FAIL).
## Verdict rule
Adopt if any candidate passes A1-A3. Otherwise reject; CF1 closes with the colour horizon as interpretation only.
