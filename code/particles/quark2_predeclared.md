# Quark masses with flicker duty p = |q| - pre-declared (2026-12-06)
Rule family: sqrt(m_i) = A (1 + k cos(delta + 2 pi i/3)), with k^2 = 2 f(p), f(1) = 1 (leptons, pole masses).
Inputs: M_Z Yukawas (quark_disp), Monte Carlo errors. Needed f from data: f = k^2/2 for up (p=2/3), down (p=1/3).
DISCLOSURE: the needed k values (1.82 up, 1.58 down) are already known (quark_disp.json); the simple guess k^2 = 2/p was checked mentally
 before this file (fails for down). Hence the test is STRUCTURAL:
Q1 PASS if the needed f(1/3), f(2/3), f(1)=1 are monotonic in p (so some steadily varying duty rule could fit). If non-monotonic, no rule
   that depends only on |q| and changes steadily can fit.
Q2 Phase (not looked at before this file): delta_q = 2|q|/9 (leptons 2/9 at |q|=1): up 4/27 = 0.1481, down 2/27 = 0.0741.
   Fit delta for each family using its own k. PASS if both within 3 sigma (MC) or within 5% if errors are smaller.
