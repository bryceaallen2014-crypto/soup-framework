# SEA-T8 tilt - does one simple rule set how far quarks tip toward the 3D share? (S12)

Pre-registered 13 Dec 2026 (20:20 CT), before the error analysis and chance check are computed.
Disclosure: central tilts already computed and shown (beyond 45 deg: up-type +6.2 / down-type +2.5 deg at quoted masses; +7.2 / +3.0
at 91 GeV), i.e. central ratio ~2.4-2.5. Charge (2/3 vs 1/3) was mentioned as giving 2. So this test is mainly about whether the
measured ratio's UNCERTAINTY admits 2, and whether such a match would beat chance.

## Observable
Tilt D = (angle of the sqrt-mass vector from (1,1,1)) - 45 deg, for up-type (u, c, t) and down-type (d, s, b). Test quantity:
ratio D_up / D_down (any rule of the form D = k f(quark type) with a free k predicts only this ratio).
## Data (two mass sets; the rule must pass BOTH)
S1 quoted (PDG 2024): u 2.16 (+0.49 -0.26) MeV, d 4.70 (+0.48 -0.17), s 93.5 +- 0.8, c 1273 +- 4.6, b 4183 +- 7, t 172570 +- 290 MeV.
S2 all run to 91 GeV: u 1.27, d 2.90, s 55, c 619, b 2860, t 171700 MeV, each with the same RELATIVE errors as S1 (approximation).
Errors: Monte Carlo, 1e5 draws, asymmetric errors as split Gaussians; report median ratio and 95% interval.
## Candidate rules (fixed; three trials)
R1 tilt ~ |charge| -> ratio 2;  R2 tilt ~ charge^2 -> ratio 4;  R3 tilt ~ colour count (same) -> ratio 1.
## Verdict
- A rule PASSES if its ratio lies inside the 95% interval in BOTH sets.
- Chance check: P_chance = probability that a log-uniform target in [0.5, 8] has a 95% interval (same relative width as measured)
  containing at least one of {1, 2, 4}. A pass counts as SIGNIFICANT only if P_chance < 5%; otherwise CONSISTENT-NOT-SIGNIFICANT.
- If no rule passes: FAIL.
No criterion will be changed after computing.
