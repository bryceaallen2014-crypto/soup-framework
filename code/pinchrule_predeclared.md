# Pre-registration: does the soup's own strand break up at the Rayleigh-Plateau spacing? (2026-12-09 00:35)
Test of the post-hoc coincidence (B1 notes): fluid-thread pinch-off spacing / thickness = 4.507 vs soup knot width
sqrt(K/U) = 4.523 grains (K/U set from the hypercharge coupling, alpha_Y^-1 = 4 pi sqrt(K/U)).

## Disclosure (honesty about blindness)
- Closed-form rules cannot be blind: writing the rule gives the number. While designing this I worked out two naive
  bundle rules for the weak and strong forces (N strands coalesced into one thread of equal area, d = sqrt(N) grains):
  (a) coupling per strand, alpha_N^-1 = 4 pi 4.507 sqrt(N)/N: 40.0 (N=2) and 32.7 (N=3);
  (b) per-strand width universal: 56.6 for all. Targets at the sea scale: 48.3 and 51.1. Both naive rules FAIL; they are
  recorded as post-hoc failures, not hidden.
- The blind test is therefore a SIMULATION whose output is not known in advance: the soup's own strand breaking up.

## Registered prediction (code not yet written; to be run in a later session)
- Model to build: the soup twist field (the v113/v166 chain couplings, K/U = 20.46) on a 3D grid; initial state = a long
  straight strand one grain thick carrying twist, stretched as in the skin (a = 1.5), then released with small random noise
  at the expansion-paced rate (PRINCIPLES.md 6).
- Q1 (primary): if the strand breaks into separate knots, the mean spacing between them divided by the strand thickness
  is 4.51 +/- 5% (Rayleigh-Plateau inviscid value). PASS/FAIL on this.
- Q2: the knots formed keep their twist (no unwinding).
- Q3 (secondary, unscored unless Q1 passes): 2- and 3-strand bundles give the same spacing per equal-area thickness.
- If the strand does not break up at all (radial collapse or no instability), Q1 FAILS and the coincidence is set aside.
