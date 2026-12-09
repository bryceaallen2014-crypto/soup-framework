# v131b pre-registration (follow-up after v131 P2 FAIL): do radii pile up at levels?
Same model/params/sweep as wake_predeclared.md (C=0.005, gam=0.2, 60 kappa in [0.004,0.1], N=5000, seed 0).
Pool instantaneous radius r=|x| over last 1500 ticks of every kappa run (60*1500 samples) for Me=40 and Me=2.
Histogram on [0.2, 3.0], bin 0.02, normalized; smooth with 3-bin moving average.
Peaks: local maxima with prominence (scipy.signal.find_peaks) >= 0.10 * max of smoothed histogram.
Q1: Me=40 has >=3 peaks AND every consecutive peak spacing in [0.35, 0.65].
Q2 (control): Me=2 has fewer peaks than Me=40.
PASS requires Q1 and Q2. Recorded either way. v131 FAIL stands regardless.
