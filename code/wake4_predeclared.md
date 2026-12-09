# v133 pre-registration: replication of the step ladder seen (unscored) in v132
Disclosure: ladder and memories chosen AFTER seeing v132 curves (v132 itself is a registered FAIL; its
slope-0.15 rule missed slightly tilted steps). This test uses fresh data only.
Model wake3.py unchanged, C=0.005, seed=1 (v132 used seed 0). New stiffness grid: 80 log-spaced kappa in
[0.0045, 0.09] (not the v132 grid). N=3000 ticks, R = mean |x| over last 1000 ticks.
Memories: Me=10 and Me=15 (test), Me=2 (control).
Ladder fixed in advance: L = {0.44, 0.93, 1.45, 1.95} (wavelength = 1).
Occupancy f(Me) = fraction of kappa points with min |R - L| <= 0.08.
(A smooth curve would give roughly 0.16/0.5 ~ 0.32.)
Predictions:
O1: f(10) >= 0.65 and f(15) >= 0.65.
O2 (control): f(2) <= 0.45.
PASS = O1 and O2. Recorded either way.
