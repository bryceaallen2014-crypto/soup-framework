# v137 pre-registration: de Broglie wavelength from SMOOTHED speed
Identical to v136 (db_predeclared.md: theory files, kappa grid, C in {0.008,0.012}, hit rule, G1-G4 thresholds), except:
- wake7.py: DB ripple k = ALPHA*ubar, ubar = exponential moving average of |v| with time constant tau = Me = 10 ticks
  (wavelength from the clock's accumulated phase over the wake's lifetime; chosen on physical grounds, no tuning; single value).
  ubar starts at 0.14. FIX model unchanged.
- seed 4 (fresh).
Steady-orbit theory unchanged (ubar = u on a steady orbit).
PASS = G1..G4. Recorded either way.
