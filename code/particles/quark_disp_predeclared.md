# Displacement rule on quarks - pre-declared (2026-12-06)
Rule (from mass_disp): sqrt(m_i) = A(1 + k cos(delta + 2 pi i/3)), equipartition k = sqrt2  <=>  Q = sum m/(sum sqrt m)^2 = 2/3.
Inputs: M_Z-scale Yukawa couplings (Antusch, Hinze, Saad 2025, 2024 PDG input), ratios only; Monte Carlo over 1-sigma errors.
Q1 up-type (u,c,t): PASS if |Q-2/3| < 2 sigma.   Q2 down-type (d,s,b): same.
Q3 (scheme check, reported): charged leptons at M_Z vs pole masses.
If a family fails, report the k it needs (k = sqrt(2(3Q-1))) - a family-dependent breathing/directional split would be a new rule, not a pass.
Not counted: sign-flipped or mixed-family combinations (known post-hoc patterns, e.g. -sqrt(m_s), sqrt(m_c), sqrt(m_b)).
