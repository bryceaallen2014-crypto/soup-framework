# v132 pre-registration: continuous pushes + memory sweep
Model wake3.py (fixed before scoring): continuous-time version of v131. 10 substeps per tick, ripple J0(2*pi*r)
laid continuously, decay exp(-age/Me), drag equivalent to 0.2/tick, C=0.005 (unscored calibration: free speed
0.13-0.15 per tick for Me 5-30, matches v131). seed 0.
Bowl sweep: same 60 kappa log-spaced in [0.004,0.1]; N=3000 ticks; R = mean |x| over last 1000 ticks.
Memories: Me in {5,10,15,20,30}; control Me=2.
Plateau rule identical to v131: runs of >=3 consecutive kappa points with |dlogR/dlogkappa| < 0.15; level = median R.
Prediction S1: at least one Me in {5,10,15,20,30} has >=2 plateaus with every consecutive spacing in [0.35,0.65].
Control S2: Me=2 has 0 plateaus.
PASS = S1 and S2. Look-elsewhere: 5 memories tried; a PASS from a single memory is reported as such.
Unscored diagnostic: orbit roundness = std(|x|)/mean(|x|) over last 1000 ticks.
