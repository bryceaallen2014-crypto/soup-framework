# v140 pre-registration: add clock time dilation (knot ticks in proper time) to v139
Model dilate.py: as inert.py but ticks every 1 unit of proper time; field phase uses lab time between ticks; Me=10.
Theory (computed before sims): with dilation the tangential wake force has one sign at all R in 0.2-2.5 (C=+1 convention: negative),
no zero crossings -> no ground orbit, no ladder. v139's ground orbit is predicted NOT to survive.
Sims: w=0.08; starts R0 in {0.3,0.6,0.9,1.2,1.5}; N=6000 ticks.
D1: C=-3e-4 (v139's 'radiating' sign): no run ends within 0.05 of 0.439, and R_final > 1.3*R0 for all starts (outward).
D2: C=+3e-4: R_final < 0.5*R0 for all starts (collapse).
PASS = D1 and D2 (i.e. theory confirmed: dilation destroys the ground orbit). Recorded either way.
