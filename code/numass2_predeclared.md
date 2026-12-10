# v266 pre-registration: v200's neutrino-mass prediction against 2026 data
Filed 10 Dec 2026 before computing. Follows v200 (flagged sign-flip variant, Brannen prior art: Q = 2/3 with -sqrt(m1); normal
ordering; m1 = 0.37 meV, sum 0.0591 eV with NuFIT-type splittings).
Data looked up before filing (disclosed):
- JUNO 2026 (arXiv 2609.37895; 207.2 live days): dm21^2 = (7.388 +- 0.078)e-5 eV^2; dm31^2 = +2.509 (+0.027 / -0.025)e-3 eV^2 (NO),
  -2.482e-3 (IO); with accelerator data normal ordering favoured at >= 2.1 sigma (one-sided), Bayes factor 10.2.
- DESI DR2 Results IV (arXiv 2607.27410), LambdaCDM, 95%: sum < 0.0642 (DR2 BAO + Planck + ACT), < 0.0565 (DR2 BAO without Lya full
  shape + new ground-based CMB), < 0.0592 (BAO + Lya FS + CMB; the paper's note: nearly identical to the 0.059 eV floor; inverted
  ordering excluded at > 3 sigma); < 0.0654 with DES-Dovekie SNe. w0waCDM: < 0.166, < 0.128.
- v200's code was not saved; the rule is rebuilt from its pre-registration (stated above). Disclosed.

## Criteria
- N1 (recompute): Q = 2/3 with -sqrt(m1), JUNO NO splittings; report m1, m2, m3, sum, the NO floor (m1 = 0), and the error from the
  splitting uncertainties.
- N2 (cosmology, LambdaCDM - the background Gyre uses, Lambda an input): PASS if sum < 0.0592 (the headline combination);
  FAIL if sum > 0.0642; MARGINAL in between or if only the stricter 0.0565 combination excludes it. Expectation: sum ~0.0591, sitting on
  the 0.0592 line and above 0.0565: MARGINAL - and every normal-ordering spectrum with a light m1 shares this status.
- N3 (ordering): the variant needs normal ordering. PASS if current data favour NO (they do: JUNO + accelerators, DESI).
- N4 (distinctness): how far the variant's sum is from the NO floor, compared with the best foreseeable sigma(sum) ~0.01 - 0.02 eV;
  and its effective Majorana mass range for 0nu-beta-beta (Majorana phases free) against next-generation sensitivity (~10 - 20 meV).
  Expectation: the variant differs from "m1 = 0" by < 1 meV in the sum - not separable; its testable content is "normal ordering
  with a nearly massless lightest neutrino", shared with many models.

## Recorded limits
DESI bounds assume three degenerate states (the physical NO spectrum gives slightly different bounds); the sign flip has no Gyre
mechanism (v200); evolving dark energy would loosen the bounds, but Gyre takes Lambda as a constant input.
