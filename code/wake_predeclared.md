# v131 pre-registration: self-generated guide wave ("wake") quantizes orbits
Date: 2026-12-08. Open problem 1 (positions/packets from the sea), first test.

Model (wake.py, fixed before scoring): knot at x ticks once per de Broglie period; each tick deposits
ripple J0(2*pi*|y-x_n|) (wavelength 1) decaying as exp(-age/Me). Update per tick:
v <- v(1-0.2) - C * grad(sum of past ripples)(x) - kappa*x ;  x <- x + v.  C = 0.005 (walking threshold
region found in unscored calibration, disclosed). History kept to 6*Me ticks. Initial v ~ N(0,1e-3), seed 0.

Sweep: kappa = 60 log-spaced values in [0.004, 0.1]. Each run N=5000 ticks; R = mean |x| over last 1500 ticks.
Memories: Me = 40 (high) and Me = 2 (low, control).

Metrics:
- res(Me): RMS residual of log R vs log kappa after quadratic fit in log kappa.
- plateaus: in kappa order, runs of >=3 consecutive points with |dlogR/dlogkappa| < 0.15
  (central differences); level = median R of run.

Predictions:
P1: res(40)/res(2) >= 3.
P2: Me=40 has >=2 plateaus, and every spacing between consecutive levels is in [0.35, 0.65] (half-wavelength quantization).
C1 (control): Me=2 has 0 plateaus.
PASS overall requires P1, P2, C1. Any failure is recorded as is.
Caveat stated in advance: this is a single-particle classical pilot-wave (walking-droplet type) mechanism;
it cannot by itself give two-particle configuration-space guidance (needed for Bell, v126).
