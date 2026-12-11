# v326 pre-registration: a frozen relic field (thawing quintessence) as the mechanism behind dark energy - user's "vents and fish"
Filed 11 Dec 2026 (17:40 CST) before fitting. User option 1 (17:34). Idea (17:26): dark energy is the symptom of an unmeasured
mechanism - a relic degree of freedom frozen in an in-between 2D/3D state since the flash, whose particles' mass "doesn't make sense".

## Model (code/frozen.py; data, likelihood, fitter as v283/v325)
A very light field (mass ~ H0 ~ 1e-33 eV) held frozen by cosmic friction acts as w = -1, then thaws. For any thawing field near
w = -1, Scherrer & Sen (2008, PRD 77, 083515) give one-parameter w(a):
  1 + w(a) = (1 + w0) [F(Omega(a))]^2 / [F(Omega0)]^2,  F(x) = 1/sqrt(x) - (1/x - 1) artanh(sqrt(x)),
  Omega(a) = [1 + (1/Omega0 - 1) a^-3]^-1,  rho_de(a) = rho_de0 exp(3 Int_a^1 (1 + w)/a' da').
One extra number, w0 in [-1, -0.5] (a thawing field cannot go below -1: no phantom crossing). Twist field is NOT used (v205 failed).
## Criteria
- R1: delta AIC (= delta chi2 + 2) vs LambdaCDM <= -2 -> the frozen field beats LambdaCDM after its cost. Expectation: PASS, modest.
- R2: ranked against v325 (QCD -3.89, particle-making -3.61, 4 Dec model -2.92, constant tension + drain -0.52, all delta AIC).
  Reported, not graded.
- R3 (predictions recorded): w0; rho_de(z)/rho_de(0) at z = 0.5, 1, 2, 2.5, 3; w never below -1 (by construction).
## Recorded limits
Scherrer-Sen is the slow-roll thawing approximation (accurate to ~1% in w for 1 + w0 <~ 0.3); background only; no coupling to
matter (fifth-force limits require it tiny); the in-between 2D/3D origin is interpretation, not derived.
