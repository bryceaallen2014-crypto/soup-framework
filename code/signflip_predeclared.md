# v269 pre-registration: is the neutrino "sign flip" just the three-state circulant's own output? (paper + arithmetic)
Filed 10 Dec 2026 before computing. Follows v199 (charged leptons: three-state circulant H = a + b S + b* S^-1 gives Q = 2/3),
v200 (neutrinos: plain positive-root rule has no solution; flagged sign-flip variant, Brannen prior art, works), v266 (variant with
JUNO 2026: m1 = 0.36 meV, sum 0.05905 eV). No new literature; Brannen's neutrino phase relation (delta_nu = delta_e + pi/12) recalled
from memory as prior art, to be reported only.

## Claim to test
H's eigenvalues are lambda_k = M (1 + sqrt2 cos(delta + 2 pi k / 3)) (r = sqrt2 <=> Q = 2/3); masses are m_k = lambda_k^2. For ANY
signs, sum lambda = 3M and sum lambda^2 = 6 M^2, so Q = sum m / (sum lambda)^2 = 2/3 holds with SIGNED roots by construction. An
eigenvalue is negative when cos(theta) < -1/sqrt2, i.e. theta in (3 pi/4, 5 pi/4). The sign of a fermion mass eigenvalue is
unphysical (removable by a chiral phase), so "one negative root" would be a phase range, not an extra rule.

## Criteria
- S1 (algebra): verify Q = 2/3 for signed eigenvalues of the circulant for random delta (numerically, 1e-12). PASS expected.
- S2 (neutrinos): fit the circulant to the v266 masses with lambda_1 = -sqrt(m1). PASS if a single phase delta_nu reproduces all three
  masses with r = sqrt2 (residual < 1e-9 relative) and exactly one eigenvalue negative. Expected PASS.
- S3 (charged leptons): delta_e = 0.2222 puts all three eigenvalues positive (the electron's factor small but > 0). Report the phase
  windows: all-positive vs one-negative. Expected: charged leptons in the all-positive window, neutrinos in the one-negative window.
- S4 (observation, NOT graded, look-elsewhere flagged): delta_nu - delta_e compared with pi/12, modulo 2 pi/3.
- Consequence if S1-S3 pass: v200's "unexplained sign" is withdrawn - the neutrino rule is the same circulant as the charged leptons,
  with its phase in a different window. The phase itself (delta_nu) remains an input, like delta_e (v264).

## Recorded limits
Q = 2/3 for neutrinos is still an assumption (not measured); Majorana vs Dirac not addressed; the sign is removable only if nothing
else (e.g. a Majorana condition) fixes relative phases.
