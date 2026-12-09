# v136 pre-registration: de Broglie wavelength -> Bohr-like (speed x radius) ladder
Models (wake6.py): FIX ripple k=2*pi (droplet-like); DB ripple k = ALPHA*|v| at deposit, ALPHA=2*pi/0.14
(de Broglie: moving clock's ripple wavelength ~ 1/speed; lambda=1 at u=0.14). Me=10, gam=0.2.
Theory (orbit_theory_db.py, computed before sims; th_{FIX,DB}_{0.008,0.012}.npy): steady orbits, stable bands dkappa/dR<0.
 DB rungs in speed*radius identical at both speeds (0.030-0.071, 0.103-0.141, 0.174-0.212, 0.246-0.282, ...);
 FIX rungs in radius identical at both speeds (0.15-0.51, 0.71-1.01, 1.22-1.52, 1.73-2.03, ...).
Sims: C in {0.008, 0.012}; 50 kappa log-spaced in [0.004,0.08]; seed 3; start at centre with v=(0.14,0); N=3000;
R = mean|x|, u = mean speed over last 1000 ticks. Hit = |R - nearest stable predicted radius at that kappa| <= 0.05.
G1: DB sims hit DB theory >= 0.60 at both C.
G2: DB sims: hit(DB theory) >= 1.5 x hit(FIX theory), at both C.
G3 (discrimination control): FIX sims: hit(FIX theory) >= 1.5 x hit(DB theory), at both C.
G4 (Bohr signature in sims): DB hits assigned to rung n = DB band index. For every rung hit at both speeds (need >=2 such rungs):
  mean(u*R) at C=0.012 / mean(u*R) at C=0.008 within [0.92, 1.08], AND mean R ratio (0.012/0.008) <= 0.90.
PASS = G1..G4. Scored on mean radius (wobble-averaged), per v135 lesson. Recorded either way.
