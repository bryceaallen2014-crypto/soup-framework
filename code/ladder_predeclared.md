# v134 pre-registration: theory-derived ladder vs simulation (fresh data)
Theory (orbit_theory.py, computed BEFORE this test; outputs orbit_theory_Me10.npy, orbit_theory_Me15.npy):
steady circular orbits of wake3.py; tangential balance F_t = drag*u sets speed u(R); radial balance gives kappa(R).
Stable bands = contiguous R with dkappa/dR<0 (static criterion; ignores wobble instabilities - stated approximation).
Me=10 bands: 0.20-0.51, 0.71-1.02, 1.21-1.54, 1.68-2.59. Me=15: 0.20-0.50, 0.72-1.00, 1.23-1.50, 1.73-2.01, 2.23-2.52.
For a given kappa, predicted radii = R on each stable band where kappa(R)=kappa (linear interpolation).
Simulation: wake3.py, C=0.005, seed=2 (new), 70 kappa log-spaced in [0.005,0.085] (new grid), N=3000, R = mean|x| last 1000 ticks.
Memories Me=10, Me=15; control Me=2 (its R scored against the SAME Me-10 and Me-15 predictions = chance level).
Hit: |R_sim - nearest predicted radius at that kappa| <= 0.05.
H1: hit fraction >= 0.60 for Me=10 and for Me=15.
H2: hit fraction >= 2 x control hit fraction (control scored vs that Me's theory), for each Me.
H3: hits fall on >=3 distinct stable bands, for each Me.
PASS = H1,H2,H3 for both memories. Bar chosen by Claude (user deferred). Recorded either way.
Disclosure: v133 data had been seen before the theory was computed; theory uses no simulation data.
