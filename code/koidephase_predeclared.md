# v264 pre-registration: is the Koide phase exactly 2/9, and can Gyre's three-state structure supply it?
Filed 10 Dec 2026 before the computations below. Follows v199 (three-state circulant forces Q = 2/3) and v202 (gate/lattice phases
are multiples of pi; 2/9 rad is not; delta an input).
Data (looked up before filing): PDG 2025/2026 m_e = 0.51099895000(15) MeV, m_mu = 105.6583755(23) MeV, m_tau = 1776.93 +- 0.09 MeV
(Belle II 2023: 1777.09 +- 0.14). Already computed while choosing the test (disclosed): from all three masses delta = 0.2222248 +- 0.0000063,
i.e. 2/9 at 0.4 sigma.
Literature recalled, not re-read: Brannen's observation that delta is very close to 2/9; I recall a value near 0.22222204 when Q = 2/3
is imposed, which would sit ~2e-7 below 2/9.

## Setup
sqrt(m_k) = M (1 + r cos(delta + 2 pi k / 3)), k = 0 (tau), 1, 2. Q = 2/3 <=> r = sqrt(2). In Gyre's circulant H = a + b S + b* S^-1
(S = cyclic shift of the three grain states), delta = arg(b) and the gauge-invariant quantity is the flux through the three-state
loop, Phi = arg(b^3) = 3 delta (mod 2 pi).

## Criteria
- K1 (exactness): impose Q = 2/3 exactly (r = sqrt 2) and solve delta from m_e/m_mu alone (error propagated from the mass errors).
  PASS if |delta_emu - 2/9| < 3 sigma. Expectation (from the recalled value): FAIL - delta is near 2/9 but not equal once Q = 2/3 is
  exact, so no mechanism giving exactly 2/9 can be right if Q = 2/3 is exact.
- K2 (tau mass): Q = 2/3 with m_e, m_mu predicts m_tau; report pulls against PDG (1776.93 +- 0.09) and Belle II (1777.09 +- 0.14).
  Also the m_tau implied by delta = 2/9 exactly with r = sqrt 2 and M fixed by m_mu (a second, different prediction).
- K3 (mechanisms, fixed list; a mechanism must use Gyre structure, not a fitted number): flux Phi = 3 delta against
  C1 Aharonov-Bohm flux for fractional charge q through a unit flux quantum, Phi = 2 pi q, q in {1/3, 2/3, 1} (mod 2 pi);
  C2 geometric (Berry) phase of the sqrt(m) direction around the Q = 2/3 cone (half-angle 45 deg about (1,1,1)): s x solid angle,
       s in {1/2, 1}, solid angle 2 pi (1 - cos 45 deg);
  C3 the same solid angle divided among the three states (Omega / 3);
  C4 Phi = Q (in radians) - listed only as the numerical observation; no mechanism, cannot pass.
  PASS for a mechanism if it lands within 3 sigma of 3 delta_emu (K1 precision) - or of 3 delta from all three masses if K1's value is
  not used. Expectation: none of C1-C3 is close (all differ at O(1)).

## Recorded limits
Pole masses (Koide's relation is known to hold for pole, not running, masses); whether Q = 2/3 is exact is itself only known to ~1e-5.
