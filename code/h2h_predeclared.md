# v325 pre-registration: head-to-head of the dark-energy drift explanations on IDENTICAL data (DESI DR2 + compressed Planck + Pantheon+)
Filed 11 Dec 2026 (17:08 CST) before fitting. User option 1 (17:01): does dark matter trading energy with a CONSTANT boundary tension
explain DESI's hint as well as the rivals?

## Models (same likelihood as v283/v309-v313; LambdaCDM chi2 1402.114)
- B QCD dark energy (v283): delta chi2 -7.89, 2 extra numbers (reused; same data and code path).
- C particle-making rate + floor (v310): -7.61, 2 extra (reused).
- D the 4 Dec clumping model (code/step3/drivers.py kind 'c': clumping-driven switch-on plus dark matter drained into dark energy;
  numbers k, tau), refitted on this likelihood (h, omega_c, log k, tau free; omega_b 0.0224 as in step 3). 2 extra.
- E constant tension + dark-matter drain (interacting vacuum, w = -1 exactly): Q = xi H rho_c, so rho_c = rho_c0 a^-(3+xi),
  rho_de = rho_de0 - xi rho_c0 (a^-(3+xi) - 1)/(3+xi); xi free in sign (xi > 0: dark matter -> tension). 1 extra.
## Criteria (code/h2h.py)
- H1: rank B-E by delta AIC = delta chi2 + 2 x (extra numbers). Reported in full.
- H2 (the user's question): E (constant tension + drain) counts as "explains the hint as well as the rivals" if its delta AIC is
  within 2 of the best of B, C, D. Expectation: uncertain; literature after DESI DR2 is split.
- H3 (reported): E's best xi and the sign of the energy flow; whether E's dark energy goes negative before z = 3 (the "unphysical"
  worry in the literature); D's dark-matter loss.
- Growth (S8) tie-break: DEFERRED - only D and E change dark matter, and a fair growth comparison needs the same growth code for all
  models; recorded as the next step, not graded here (a deviation from the option's wording, stated before fitting).
## Recorded limits
Background only; compressed CMB; B and C numbers reused from their own runs (same likelihood).
