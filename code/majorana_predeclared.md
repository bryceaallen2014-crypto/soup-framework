# v277 pre-registration: does Gyre's three-state circulant require (or allow) Majorana neutrinos? (paper + numerics, thorough)
Filed 10 Dec 2026 before computing. User (strongly) expects Majorana neutrinos and asked for a thorough test. Follows v269 (neutrinos fit
the circulant H = a + b S + b* S^-1 with masses m_k = lambda_k^2, one negative eigenvalue; delta_nu complex), v276 (exact charge
equality <=> Majorana).
No new literature. Standard facts (recalled): a Majorana mass term nu_i^T C nu_j M_ij keeps only the SYMMETRIC part of M (the bilinear
is symmetric in i, j); Majorana phases (incl. relative CP signs) are physical and show up in neutrinoless double-beta decay; for Dirac
masses only Y Y^dagger is observable, so eigenvalue signs of a Hermitian root matrix are unobservable. Seesaw: m_nu = Y_D M_R^-1 Y_D^T v^2.

## Readings tested (all fixed now; each graded)
- M1 (circulant AS the Majorana mass, in the grain basis): only (H + H^T)/2 survives = a + Re(b)(S + S^-1). PASS (Majorana direct reading
  viable) if its spectrum can fit the v266 masses (two distinct splittings). Expectation: FAIL - the symmetric part has a degenerate pair
  (S + S^-1 has eigenvalues 2, -1, -1), so dm21^2 = 0.
- M2 (seesaw, circulant as Dirac Yukawa, simplest M_R = M x identity, the only Z3-symmetric choice without new parameters):
  m_nu ~ H H^T. PASS if it fits. Expectation: FAIL - H H^T has eigenvalues lambda_0^2 and lambda_1 lambda_2 (twice): degenerate.
- M3 (seesaw with M_R also a three-state circulant, one new complex parameter): does it fit, and does it reproduce v269's lambda^2 masses?
  Reported: number of new parameters needed; graded PASS only if the fit needs no parameter beyond v269's (i.e. predicts the same masses).
  Expectation: FAIL (needs new parameters; no prediction).
- M4 (Dirac reading = v269): masses lambda^2 fit exactly (v269); signs unobservable. Recorded as the reading the circulant natively supports.
- Overall verdict: "Gyre REQUIRES Majorana" if M1 or M2 passes and M4 is ruled out; "Gyre ALLOWS Majorana only with extra structure" if
  only M3 works; "Gyre's circulant points to Dirac" if M1-M3 fail. Expectation: the last.
- Consequence fixed now: whichever way it goes, record what experiment decides (neutrinoless double-beta decay; v266 m_bb 1.2-3.9 meV).

## Recorded limits
Grain basis assumed physical for M1 (the natural one in Gyre); M_R structures beyond identity/circulant not surveyed; one-generation-
universal normalisations.
