# SEA-T7 nukoide - are neutrinos balanced knots too? (S11 applied to neutrinos)

Pre-registered 13 Dec 2026 (20:05 CT), before the splitting values are looked up in this session and before solving.
Disclosure of prior exposure: Gyre (pinned) did a related fit in 2026 (v200/v266: a sign-flipped Koide rule, normal ordering, sum
~0.059 eV, lightest ~0.4 meV). I remember that outcome; this run is fresh from the Sea's S11 and fixes its own rules below.

## Rule (fixed)
sqrt-amplitudes r_k = M (1 + sqrt2 cos(delta + 2 pi k / 3)), k = 0, 1, 2 (S11 balance, Q = 2/3 automatically, signed r allowed);
masses m_k = r_k^2. Free: M > 0 and delta. Fit EXACTLY to the two measured splittings (dm21^2 = m2^2 - m1^2 > 0 always;
|dm3l^2| for normal ordering m3 > m2 > m1, or inverted m2 > m1 > m3), assigning the three masses to the three neutrino states in
every order allowed by the ordering. Report ALL solutions.
## Inputs
Mass splittings: NuFIT 6.0 (2024) best fits for each ordering; if JUNO has published a more precise dm21^2 / dm31^2, report that
too (verdict on NuFIT 6.0). Cosmology: DESI DR2 + CMB 95% upper limit on the sum (LambdaCDM) as published.
## Verdict
- PASS: at least one solution in the FAVOURED ordering (normal) with sum below the cosmological 95% limit.
- TENSION: solutions exist only in inverted ordering, or only above the limit.
- FAIL: no solution at all.
Reported: lightest mass, sum, m_beta (kinematic, KATRIN-type) and m_bb (if Majorana; Sea says Dirac - informational only).
No criterion will be changed after computing.
