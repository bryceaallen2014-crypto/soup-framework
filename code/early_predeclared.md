# v216 pre-registration: does the grain noise that makes today's dark energy stay quiet in the early universe? (numerics)
Date 2026-12-09 20:00. Claude, own intuition. Gives v213/v215 a failable test (v215 was framing only).
Model: v213's rule taken literally - every grain (spacetime event) adds a random +-1, so Lambda(t) = alpha * W(V)/V with W a random walk
in the past light-cone 4-volume V and alpha = 1 (no tuning; v213 states the +-1 rule). Engine: code/ever.py history() (everpresent-Lambda,
Ahmed-Dodelson-Greene-Sorkin 2004 recipe), wb = 0.0224, wc = 0.120, grid from a = 1e-8. Secondary run: alpha = 0.72 (v213's best match today).
Known worry (prior art): the fluctuating dark energy tracks the dominant density at all epochs (Ahmed et al. 2004; Barrow 2007).
Bound used (deliberately lenient): early dark energy fraction |Omega_DE| < 0.06 (Doran & Robbers 2006, 95%); Planck limits are ~0.02 or tighter.

E1 Early quiet (kill test). Sample 2000 histories at alpha = 1. Among histories that do not collapse (H^2 > 0 throughout), count those with
   |Omega_DE| < 0.06 at z = 1090 AND at the earliest grid point (z ~ 1e8, radiation era, BBN-like). PASS if that fraction >= 5%.
   FAIL if < 5% (the soup's untuned noise needs a 1-in-20 accident to leave the early universe intact).
E2 Bridge rescue (v215). A fixed budget pins the walk's end: Var = N(1 - N/N_tot). With 1/13 of the budget used today, compute the factor by
   which this lowers the early-time rms. Rescues E1 only if it lowers early rms by a factor >= 3. Expect no rescue.
E3 Record only (no pass/fail): among E1-passing histories with Omega_DE today in 0.6-0.8, the fraction whose dark energy density falls
   from z = 0.5 to z = 0 (the direction DESI DR2 prefers, 3.1 sigma, w0 > -1).
Variant budget: alpha is fixed by v213; any alternative noise rule (e.g. positive-only, local-not-light-cone) counts as a variant (max 3).
