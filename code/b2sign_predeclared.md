# v287 pre-registration: B2 sign check - does Gyre give "matter iff positive CMB rotation"?
Filed 10 Dec 2026 (20:35 CST) before computing. User chose option 1 after v286.

## Literature read (disclosed)
- CMB convention: beta > 0 = clockwise rotation on the sky; for L = -(1/4) g phi F Ftilde, beta = (g/2)[phi(t0) - phi(t_emit)]
  (Cosmoglobe DR1 II; arXiv 2209.07804; 2601.13624).
- arXiv 2609.25202 "Cosmic Birefringence and Axiogenesis": L = (phi/32 pi^2 f)(c_Y g'^2 B Btilde + c_W g^2 W Wtilde), c_gamma = c_Y + c_W;
  beta = -(alpha c_gamma / 4 pi)(theta_0 - theta_LSS); electroweak axiogenesis Y_B = (45 c_B / 2 pi^2 g*) thetadot/T at T_EW with
  c_B = -(12/79) c_W + (direct fermion couplings). Their minimal models give beta > 0 for Y_B > 0.

## Chain for Gyre (route B of v286)
- Gyre's twist has no direct fermion couplings (leptons are point fields; the twist is light) -> c_B = -(12/79) c_W at the EW-type step.
- Same-sense slips (v232 assumption): sign(theta_0 - theta_LSS) for the late slip = sign(thetadot) of the early slip.
- Then sign(beta) = -sign(c_gamma thetadot); route-B baryons: sign(Y_B) = sigma x sign(-c_W thetadot), where sigma is the sign of
  route B's transport coefficient relative to electroweak axiogenesis.
- So sign(Y_B)/sign(beta) = sigma x sign(c_W c_gamma). Observed: Y_B > 0 and beta > 0 (ACT DR6 0.20 +- 0.06 deg; ACT+Planck 0.28).

## Criteria
- T1 (calibration): chemical-equilibrium solver (species Q, u, d, l, e per generation, Higgs; multiplicities 6,3,3,2,1,4; fast
  processes as equilibrium conditions; every conserved charge, including hypercharge, set to zero; weak-sphaleron source S).
  EW regime (all Yukawas and CKM mixing fast, no L violation). PASS if |B/S| = 72/79 (= 6 x 12/79) exactly, and B = (28/79)(B - L)
  for an unbiased run with B - L given (standard result). This fixes sign(S) relative to c_W thetadot.
- T2 (sigma): route-B regime at T ~ 5e9 GeV: weak + strong sphalerons, Yukawas t, b, c, tau fast (u, d, s, e, mu not), Q2-Q3 mixing
  fast, washout mu_l + mu_H = 0 for every lepton flavour; final B = (28/79)(B - L) at washout freeze-out. sigma = sign(B_routeB / B_EW).
  Robustness: also (a) s and mu Yukawas fast, (b) washout on tau only, (c) washout on the e-mu combination only. sigma is ROBUST if all
  agree. Also report |c_eff| = |B|/(6|S|) vs the 0.1 used in v286 (M1 requirement scales as 1/c).
- T3 (coupling sign): Gyre does not yet fix sign(c_W) vs c_gamma. Candidate principle P-light: "the twist couples to light only" =
  no Z-photon coupling -> c_W/c_Y = tan^2 theta_W > 0 -> sign(c_W c_gamma) = +1. Recorded as a NEW principle needing the user's
  sign-off; without it the sign check is undetermined.
- T4 (verdict): with P-light and same-sense slips, CONSISTENT (pass) if sigma = +1 (matter with beta > 0); FAIL if sigma = -1
  (route B would then need opposite-sense slips or c_W opposite to c_gamma). Expectation: none - a one-bit postdiction, ~50/50;
  weak guess sigma = +1. This is a consistency check on known signs, not a prediction of a new number.

## Recorded limits
Massless-species equilibrium (no mass corrections); flavour regimes approximate; c_Y sources no fast process (abelian, v286 S3);
the late slip's coupling ratio is assumed equal to the early one's (one twist field).
