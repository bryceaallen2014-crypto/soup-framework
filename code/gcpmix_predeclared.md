# v281 pre-registration: lepton mixing and the CP phase from Gyre's generalized CP symmetry (paper + numerics)
Filed 10 Dec 2026 before computing. Follows v280 (lepton circulants obey H* = P H P exactly: a generalized CP symmetry, CP x triangle
reflection), v278 (Majorana reflection seesaw), v264/v269 (charged-lepton and neutrino circulant phases). Known gap: identical bases give
no mixing.
Data (looked up earlier this session, disclosed): JUNO 2026 sin^2 theta12 = 0.3036 +- 0.0064; NuFIT 6.0 (NO, IC24 with SK) sin^2 theta13 =
0.02215 (+-0.00057 used), sin^2 theta23 = 0.470 (+0.017 / -0.013; 0.017 used both sides), delta_CP = 212 (+26 / -41) deg.
Literature recalled: generalized CP theorems (Harrison-Scott mu-tau reflection; Grimus-Lavoura): a generalized CP X that maps each mass
eigenstate to itself in both sectors acts as ordinary CP, forcing CP conservation (Dirac phase 0 or pi; Majorana phases 0 or pi).

## Paper step (written before computing)
In each sector the eigenvectors are the Fourier vectors F_k, and P F_k* = F_k: the generalized CP maps every mass eigenstate to itself.
Therefore, if both sectors keep the SAME generalized CP, all CP phases vanish: delta_CP in {0, pi}. Mixing needs the neutrino circulant
to sit in a basis rotated by R relative to the charged leptons; keeping the shared symmetry requires R real orthogonal and R P = P R:
a one-angle rotation theta inside P's +1 eigenspace (span of e0 and (e1 + e2)/sqrt2), up to a sign on (e1 - e2)/sqrt2.

## Criteria
- G1 (CP): the Jarlskog invariant J of the resulting PMNS is 0 for all theta (to 1e-12). PASS expected -> PREDICTION delta_CP = 0 or 180 deg.
- G2 (angles): scan theta in [0, pi) (both signs). PASS if one theta puts all three angles within 3 sigma simultaneously.
  Expectation: FAIL - one angle for three observables.
- G3 (data on G1, reported): delta_CP = 180 deg vs NuFIT 6.0 NO 212 (+26 / -41): ~1.2 sigma (allowed now); 0 deg disfavoured. Decided by
  DUNE / Hyper-Kamiokande.
- Look-elsewhere: only this one-parameter family (forced by the symmetry); no other mismatch forms will be tried in this test.

## Recorded limits
Same circulant phases as fitted (v264 delta_e, v269 delta_nu); label assignment of flavours by the charged-lepton masses; Majorana phases
ignored for the angles; leading order.
