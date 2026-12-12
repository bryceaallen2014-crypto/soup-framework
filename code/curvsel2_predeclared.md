# v344 curvsel2 — valid rerun of v343: does the sponge horizon choose its interior curvature?

Pre-registered 12 Dec 2026 (00:40), before the fit. Disclosure: the same sponge data (v338) was already run through v343's INVALID
solver, whose raw output leaned closed (kappa 0.3) and was driven partly by the f 0.30 point.

## Solver (code/msurf.py, exact)
Minimal surfaces of revolution = geodesics of F^2 |dx|^2 (F = rho Omega^2), Omega = 1/(1 + kappa r^2), solved by shooting to the
rim on r = 1. Validation gate, rerun inside the script: flat disk and flat catenoid (flat_twocap.py) and the exact totally geodesic
disks at kappa = -0.5, 0.5 must agree to 1e-4 relative; otherwise INVALID. (Already checked once: agreement ~1e-9.)
Family range kappa = -0.90 ... 0.90 in steps of 0.05 (at kappa >= 1 the boundary sphere is itself a great sphere: degenerate, excluded).

## Data rule (fixed now)
v338, N = 3200 (code/twocap.json). Single caps S(f)/S_half at f = 0.1, 0.2, 0.3, 0.4; two-cap I(f)/S_half at f = 0.35, 0.40, 0.45 only
(f <= 0.30 is in the smoothed switch-on of v339-v340 and is excluded). Error 5% of each value. 7 points.

## Criteria (unchanged from v343)
chi2(kappa); kappa*, interval chi2 - chi2_min <= 1.
- FLAT SELECTED: |kappa*| <= 0.15 and kappa = 0 inside the interval.
- CURVED SELECTED: kappa = 0 outside chi2 - chi2_min <= 4; sign: kappa < 0 open (agrees with Gyre prediction 5), kappa > 0 closed.
- otherwise INCONCLUSIVE. Reported: chi2_min per point; singles-only and two-cap-only fits (not scored).
No criterion will be changed after computing.
