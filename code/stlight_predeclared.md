# v238 pre-registration: light on RANDOM SPACETIME EVENTS - does every moving observer see the same light?
Filed 10 Dec 2026 before any code was run. Follows v235-v237 (light and charges on random points in SPACE).

## Question
v235-v237 scattered grains in space, which picks out a rest frame. In the model the grains are random spacetime events (a causal
set). Does a wave operator built only from the causal order of random events respond to a wave the same way in every frame - i.e.
does light keep one speed for all observers - where a regular grid does not?

## Model
Poisson sprinkling of events at density 1 (grain length l = 1) into the past light cone of an event x, depth T. Wave operator: the
Benincasa-Dowker 4D causal-set d'Alembertian with nonlocality epsilon = 0.05 (Belenchia-Benincasa-Liberati smeared form):
B phi(x) = (4/sqrt6) sqrt(eps) [ -phi(x) + eps sum_{y < x} f(n(x,y), eps) phi(y) ],
f(n,e) = (1-e)^n [1 - 9en/(1-e) + 8e^2 n(n-1)/(1-e)^2 - (4/3)e^3 n(n-1)(n-2)/(1-e)^3],
n(x,y) = number of events causally between y and x. It uses ONLY the causal order and counting. Under Lorentz-wave operators in
Lorenz gauge each component of the light field obeys this same equation, so the scalar operator is the light operator.
Averages over 400 sprinklings at each depth T = 8 and T = 10 (more, up to 4000, if a standard error exceeds 10% of the signal).
Test waves: t^2 and x^2; e^{-i m t} with m = 0.2 (a wave at rest); a null wave e^{-i m (t - x)}; boosted waves with the same
mass m but rapidity eta = 1, 2, 3 (moving frames up to gamma = 10), k = m (cosh eta, sinh eta, 0, 0).

## Criteria
- S1 (it is a wave operator): E[B t^2]/2 and -E[B x^2]/2 agree within 20% on a common sign s = +-1; Re E[B e^{-imt}] / (-s m^2) in
  [0.7, 1.3]; the null wave gives |E[B]| < 0.3 m^2.
- S2 (relativity): for eta = 1, 2, 3 the response E[B phi_eta] equals the rest-frame response within 15%, at both T = 8 and T = 10.
- S3 (the test has teeth): a regular hypercubic grid at the same density (spacing 1) gives a response for the same boosted waves
  that differs from its rest-frame value by more than 50% at eta = 3 (computed analytically from its dispersion).

## Recorded limits
Scalar (component) wave operator only: no compact links, no ice rule and no Gauss law on spacetime events - building the charge
structure of v236 on a causal set is NOT attempted here. Flat spacetime. Finite sprinkled region (depth T).
