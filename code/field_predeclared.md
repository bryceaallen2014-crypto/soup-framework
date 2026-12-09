# v141 pre-registration: self-consistent sea + knot (no hand-chosen coupling sign, energy tracked)
Model field.py (fixed before scoring): 2D Klein-Gordon sea (c=1, gap w0=1), grid 192x192, dx=0.5, dt=0.2, sponge 16 cells;
knot M=1 in bowl wb=0.05, internal clock oscillator (proper time, q0=1), coupling g=0.3 through Gaussian kernel width 1.
Engineering check (unscored, no bowl): energy functional within ~6% (offset from grid energy definition, not dt-dependent).
Starts: R0 in {2,3,4,5,6,7,8,9,10}, circular velocity wb*R0. T=4000. R_end = mean radius over last 500; drift rates from first/last 1000.
Bohr reference (hbar/m = c^2/w0 = 1, M=1): R_n = sqrt(n/wb) = 4.47, 6.32, 7.75, 8.94, ... (R^2 step 20).
Outcome categories (assigned per run): collapse (R_end < 0.5); escape (R_end > 20 or hits sponge); frozen (|R_end-R0| < 0.3);
drifted otherwise.
S1 ground: >=7 of 9 runs end within 0.3 of a common radius R_g > 0.5.
S2 ladder: final radii form >=2 clusters (cluster = >=2 runs within 0.3; clusters separated by >=0.5), drifting runs slowed (last-1000 |dR/dt| < 20% of first-1000).
S3 Bohr: if S2, cluster R^2 spacing within 25% of 20.
No overall PASS/FAIL; each of S1-S3 recorded, plus the category of every run. Run once.
