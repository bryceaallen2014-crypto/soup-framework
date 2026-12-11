# v286 pre-registration (paper kill test): matter excess from knot handedness (B2, Dec 6) under the current model (V5)
Filed 10 Dec 2026 (20:20 CST) before computing. Thread chosen by the user (option 1).

## Background
Dec 6 route (code/gravity/baryo_predeclared.md, baryo2): knotted hypercharge lines with net handedness eps leave helical
hypermagnetic fields that turn into baryons at the electroweak crossover (Kamada & Long 2016). It passed only with eps ~ 1 and
coherence >= 4.6e5 thermal lengths; the SOURCE of eps (the CP violation) was never supplied. Since v280-v282 the lepton sector is
CP-free (generalized CP H* = P H P) and the leptogenesis CP source is an input. So the question is: does Gyre have its own CP source?

Literature calibrations (read before filing, disclosed): axiogenesis (Co & Harigaya 2019, arXiv 1910.02080; formula as quoted in
2110.05487 and 2511.10603): while electroweak sphalerons are active n_B = c_B thetadot T^2, c_B ~ 0.1; frozen at T_EW = 130 GeV;
Y_B = (45 c_B / (2 pi^2 g*)) thetadot/T at T_EW; needs thetadot_EW ~ 3.9 keV (2610.20706). Earlier asymmetry is washed out.
Wash-in leptogenesis (Domcke, Kamada, Mukaida, Schmitz, Yamada, arXiv 2011.09347; 2210.06412): high-scale CP-odd chemical potentials
reprocessed into B-L by right-handed neutrinos; no CP violation in the neutrino sector needed; works in strong washout.

## Criteria
- S0 (Sakharov audit of V5, qualitative): B violation - SM sphalerons, plus L violation from Majorana nu_R (fork NU1). CP violation -
  candidates native to Gyre: (a) the SENSE of a twist slip (thetadot sign; same-sense release, v232), (b) the medium's static one-way
  twist (user, 9 Dec; v212 H2). Out of equilibrium - a moving background (thetadot != 0) breaks CPT spontaneously.
  PASS if at least one native CPT-odd source exists. Expectation: only (a) - a static chirality (b) is P-odd but not CPT-odd and cannot
  bias particles over antiparticles by itself.
- S1 (route A: electroweak axiogenesis by slips): a slip (2 pi each; k slips = k ladder rungs) must be under way while sphalerons
  freeze out. Required total angle = thetadot_req x window, window = 3% of the Hubble time 1/(2H) at 130 GeV (freeze-out is sharp).
  PASS if k_req <= 10. Expectation: FAIL by > 1e4 (a single slip cannot be a sustained rotation).
- S2 (route B: equilibrium charge + Majorana nu_R washout freeze-out, wash-in type): a slip at the freeze-out of the lightest heavy
  neutrino's washout, T_f = M1/z_f (z_f = 5-10), with weak sphalerons active (T_f <= 1e12 GeV) gives
  Y_{B-L} ~ (45 c / (2 pi^2 g*)) (2 pi k) H(T_f)/T_f (slip spread over ~one Hubble time, the decoupling window; c = 0.1).
  Find the M1 needed for k = 1. PASS (route alive on paper) if that M1 lies inside [1e9, 1e12 z_f] GeV and below the seesaw ceiling
  6e14 GeV (Yukawa <= 1, v278). Expectation: PASS-conditional, M1 ~ 1e11 GeV, with costs listed (S4).
- S3 (route C, the original Dec 6 helicity route, from a slip after reheating): tachyonic growth of hypermagnetic helicity in a
  conducting plasma, growth rate max (alpha' thetadot/2 pi)^2 / sigma, sigma ~ 100 T, alpha' ~ 0.01; e-folds during one slip
  = alpha'^2 thetadot / (2 pi sigma). Need >= 10 e-folds. FAIL if this needs a slip shorter than the thermal time 1/T.
  Expectation: FAIL (needs thetadot ~ 1e7-1e8 T).
- S4 (costs and moratorium, stated now): any surviving route needs (i) an EARLY slip (before recombination; leaves no CMB rotation, so
  the 0.209 ladder is untouched), (ii) the twist field coupled to the SU(2)_W anomaly (not only to the photon), (iii) the slip timed
  within ~one Hubble time of nu_R washout freeze-out (a coincidence), (iv) reheating above ~M1. Under the moratorium a surviving route
  is NOT adopted without a failable prediction; candidates are recorded, not claimed.

## Recorded limits
Order-of-magnitude transport (c, c_B ~ 0.1, sign not computed); single-flavour washout; window factors are estimates (stated);
no lattice or Boltzmann solution. Numbers computed in code/b2slip.py.
