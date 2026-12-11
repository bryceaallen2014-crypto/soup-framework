# v282 pre-registration: can ONE generalized-CP-breaking ingredient give lepton mixing AND the matter excess? (numerics, joint fit)
Filed 10 Dec 2026 before computing. Follows v278 (reflection seesaw), v280 (generalized CP H* = P H P blocks leptogenesis; radiative
corrections split heavy masses but keep CP), v281 (symmetric mismatches cannot make large mixing; mixing, CP phase and leptogenesis
likely share one missing ingredient). Data as v281 plus: dm21^2 / dm31^2 = 7.388e-5 / 2.509e-3 = 0.02945 +- 0.00044 (JUNO 2026),
eta_B = 6.1e-10 (washout order-of-magnitude: graded in log with sigma = ln 3).

## Placement (decided on paper)
A mismatch only between charged leptons and neutrinos cannot affect (unflavoured) leptogenesis - the heavy sector never sees the charged
leptons - so it cannot be the shared ingredient. The single ingredient that can reach mixing, CP phase and leptogenesis together is a
real rotation R between the neutrino Dirac couplings (circulant H, grain basis) and the heavy Majorana matrix: M_R = M R P R^T (still
real, symmetric, a reflection - but about a rotated axis, which breaks the shared generalized CP). Heavy masses are then split only by
the one-loop running of v280 (no extra splitting parameter).

## Model and parameters (fixed)
Y = y H / lambda_max; M = y^2 x 6.1e14 GeV x (scale set by m3); M_R(M) = M R P R^T - (2 ln(Lambda/M) / 16 pi^2)(A^T M_R0 + M_R0 A),
A = Y^dag Y, Lambda = 1.2e19 GeV; light m_nu = Y M_R^-1 Y^T v^2; charged leptons: circulant with delta_e (v264); PMNS from the two
diagonalisations. Free: 3 rotation angles + y = 4. Neutrino circulant phase delta_nu kept at v269's value (not refitted).
Observables: mass-splitting ratio, sin^2 theta12, sin^2 theta13, sin^2 theta23, eta_B = 5 (one more than parameters).

## Criteria
- K1 (joint fit): multi-start minimisation of the 5-term chi^2. PASS if the best point has every pull within 3 sigma.
  Expectation: uncertain, leaning FAIL (over-constrained; the reflection structure may resist large theta12 and theta23 together).
- K2 (prediction, only if K1 passes): delta_CP at the best fit (and its spread over all points with chi^2 < chi2_min + 4) - a genuine
  prediction for DUNE / Hyper-Kamiokande.
- K3 (cost, reported): how far the light masses' Koide Q moves from 2/3.

## Recorded limits
Leading-log running; unflavoured leptogenesis with order-of-magnitude washout; delta_nu not refitted; overall seesaw scale tied to y.
