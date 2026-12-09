# Do quark-gaps tip the sea into a locking bubble? — pre-declared (2026-12-07)
Picture (Bryce): quarks (gaps) alter the phase of the sea around them; we only see the action inside the proton; quarks
are glints of something bigger.

Sea: Z3 gauge sea (the v93 "cancel" sea), heat-bath Monte Carlo, cubic lattice.
Step 0 (fixes the bulk, no free choice): find the transition beta_c from hot/cold-start hysteresis on 12^3,
beta from 1.0 to 1.5 in steps of 0.05; beta_c = midpoint of the hysteresis window (or of the steepest plaquette jump).
Bulk set to beta_bulk = beta_c + 0.05: just inside the FREE (no-lock) phase, the most favourable setting for a bubble.
Gap rule (a gap = a missing ball): every plaquette with the gap site as a corner gets beta = 0 (its links lose stiffness).
Nothing else is changed by hand; any wider effect must be emergent.
Runs on 16^3: (i) no gaps, (ii) 1 gap, (iii) 3 gaps on a triangle of side 2 (like three quarks).
Local phase map: time-averaged plaquette value, shells around the gap centroid (plaquettes with beta=0 excluded).
Midpoint m = average of uniform-run plaquettes at beta_c - 0.05 (locked) and beta_c + 0.05 (free).
Bubble radius R = outermost shell radius whose average plaquette < m (0 if none beyond the gaps' own corners).

T1 Bubble exists: R(3 gaps) >= 2.0 lattice spacings.
T2 Grows with gaps: R(3 gaps) > R(1 gap).
T3 Proton number: R * sqrt(sigma) within 20% of 1.87 (real proton 0.84 fm x 0.44 GeV), with sigma = Creutz chi(2,2)
   from a uniform run at beta_c - 0.05 (the locked phase just across the line). Only scored if T1 passes.
My expectation, stated now: the transition is weakly first-order and the gap effect is local, so I expect T1 to FAIL
(a dip at the gaps but no bubble).
