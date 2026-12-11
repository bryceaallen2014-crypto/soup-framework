# B2: matter excess from knot handedness (opened 6 Dec 2026; reopened 10 Dec under V5)

## History
6 Dec (code/gravity/baryo*_predeclared.md): knotted hypercharge lines with net handedness eps -> helical hypermagnetic field ->
baryons at the electroweak crossover (Kamada & Long 2016). Passed only with eps ~ 1 and coherence >= 4.6e5 thermal lengths; the
CP source of eps was never supplied. Its tying temperature (T_RH ~ 4.3e8 GeV) came from the bit-valued CosMIn budget, rejected for
branch H in v267 - obsolete; V5 has no fixed reheating temperature.
v279-v282: the lepton sector is CP-free (generalized CP); the leptogenesis CP source is an input. So B2 must bring its own CP source.

## v286 (pre-registered paper kill test, code/b2slip_predeclared.md, SHA on file; code/b2slip.py, b2slip.json) - PARTIAL
- S0 PASS: Gyre's only native CPT-odd source is the SENSE of a twist slip (a moving twist, thetadot != 0, biases particles over
  antiparticles; same-sense release, v232). The medium's static one-way twist is P-odd but not CPT-odd: alone it cannot do it.
- S1 FAIL (route A, electroweak axiogenesis): sphalerons freeze at 130 GeV; the slip would need thetadot ~ 5 keV during the ~3%-of-a-
  Hubble-time freeze-out - 3.3e6 radians, i.e. ~5e5 slips. A slip is not a sustained rotation. (Literature value 3.9 keV; same order.)
- S2 PASS, conditional (route B, wash-in type with the Majorana nu_R of fork NU1): a single 2 pi slip spread over about one Hubble
  time at the freeze-out of the lightest heavy neutrino's washout gives Y_{B-L} ~ 1.9e-20 (T/GeV); the observed 8.7e-11 needs
  T_f ~ 4.6e9 GeV, M1 ~ 2-5e10 GeV (Yukawa ~ 0.006-0.009, inside the v278 seesaw range), with weak sphalerons active (T < 1e12).
- S3 FAIL (route C, the original Dec 6 helicity route from a slip after reheating): in a conducting plasma the helical field grows
  10 e-folds only if the slip lasts 1e-7 of a thermal time - unphysical. The helicity route needs a plasma-free epoch (inflation).
- S4 costs of S2 (stated in advance, all present): (i) an EARLY slip, before recombination - no CMB rotation, the 0.209 ladder is
  untouched; (ii) the twist field coupled to the SU(2)_W anomaly, not only to the photon; (iii) the slip timed within about one
  Hubble time of nu_R washout freeze-out - a coincidence; (iv) reheating above ~M1 (no conflict: V5 sets no reheating temperature).
Pause and analyse.
- Diagnosis: Gyre has a CP source (the slip's sense) but one 2 pi slip carries little charge; only a route whose freeze-out happens at
  high temperature (H/T large) turns one slip into enough matter. Majorana neutrinos (NU1) supply exactly that freeze-out.
- Possible fixes / next: compute the sign (transport coefficient c with the SU(2)/U(1) coupling ratio) - if fixed, "matter, not
  antimatter, iff the CMB rotation is positive" becomes a failable same-sense relation (both slips same sense, v232); otherwise the
  route only accommodates the matter excess.
- Questions for you: adopt S2 as Gyre's candidate route (recorded, not claimed, under the moratorium), and is a second, early slip
  acceptable in the snowglobe picture (the late slip is one bubble wall, v246)?
- Decision: route B recorded as the surviving candidate; matter excess stays ACCOMMODATED (not predicted) until a failable
  prediction exists. Routes A and C closed.
