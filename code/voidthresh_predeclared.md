# v329 pre-registration: if translation switches on at a LOCAL gravity threshold, how much faster do voids expand?
Filed 11 Dec 2026 (18:50 CST) before computing. User option 3 (18:44).

## Model (code/voidthresh.py; arithmetic)
Translation per unit volume follows the LOCAL matter density: rho_DE,local = Ode0 S(rho_local)/S(rho_mean,0), S(rho) = 1/(1 +
(rho/rho_th)^n), with v327's best fit (threshold 12.5 x today's critical density, i.e. z_th = 2.44 for the mean; n = 2.3).
Voids: rho_local = rho_mean (1 + delta(z)), delta(z) = delta0 D(z)/D(0) clipped at 1 + delta >= 0.05; delta0 = -0.5 (typical) and
-0.8 (deep void centre). Extra local expansion rate dH/H = (1/2) (rho_DE,local - rho_DE,mean) / rho_total (mean background);
extra stretch since z = 3: Int dH dt.
Ordinary gravity already makes voids expand faster: dH/H ~ -f delta / 3 (f ~ 0.5 today) - for comparison.
## Criteria
- V1 (observable?): the threshold's extra void expansion today, dH/H, compared with current void-dynamics precision (~5% on void
  expansion/velocity profiles). OBSERVABLE if > 5%; FUTURE-TESTABLE if 0.5-5%; UNOBSERVABLE if < 0.5%. Expectation: UNOBSERVABLE
  (today the mean density is ~40x below the threshold, so voids and the mean both sit at S ~ 1).
- V2 (reported): the integrated extra stretch since z = 3; the clusters' side (dense regions where translation stays OFF).
## Recorded limits
Linear growth with a clip for voids; mean background for rho_total; v327's threshold (which did not pay for itself) used as the best
available calibration.
