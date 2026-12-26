# Pre-declaration: do two circulating partners give the measured quark mixing? (S59, quark side) - 26 Dec 2026
Model: up-type and down-type quarks both circulate round the SAME three strands with balanced legs (S58 form). sqrt-mass matrix of each family
S = M [ 1 + (C e^{i phi/3} + h.c.)/sqrt2 + diag(d) ], d = strand inequality (sums to zero). Equal strands give zero mixing (muoncheck M3).
The three masses of a family fix M, the size of d and phi; ONE direction of d stays free per family -> 2 free numbers (plus discrete signs of
the roots) for 4 observables: V_us 0.225, V_cb 0.0418, V_ub 0.0037, J 3.1e-5 (values recalled from PDG-type fits). Masses at m_Z as in thirdrate.py.
- Q1 (S59's claim: small mixing is natural): over all allowed solutions (free directions uniform), the median of the LARGEST of V_us, V_cb, V_ub is
  < 0.3. PASS if so. If typical mixing is large, "both circulate -> small mixing" is not true in this form.
- Q2 (amounts): some solution has V_us, V_cb, V_ub all within a factor 1.25 and J within 1.5. PASS if so AND a control passes: random targets
  (V's log-uniform: V_us, V_cb in 0.01-1, V_ub in 0.001-1) are hit < 10% of the time on the three V's.
VERDICT: quark side SUPPORTED if Q1 and Q2 pass; PARTLY if one passes; FAILED if neither.
Expectation: Q1 FAIL (the inequality the quark masses need is large, 0.4-0.7), Q2 uncertain.
Alternative not tested: quark deviation from 2/3 caused by unequal LEGS only - that keeps strands equal and gives exactly zero mixing.
