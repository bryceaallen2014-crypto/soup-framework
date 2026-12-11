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

## v287 (pre-registered, code/b2sign_predeclared.md, SHA on file; code/b2sign.py, b2sign.json): sign check - CONSISTENT
Literature (disclosed): arXiv 2609.25202 "Cosmic Birefringence and Axiogenesis" ties beta's sign to Y_B's: beta = -(alpha c_gamma/4 pi)
(theta_0 - theta_LSS), c_gamma = c_Y + c_W, electroweak axiogenesis c_B = -(12/79) c_W (+ direct fermion couplings; none in Gyre).
CMB convention: beta > 0 = clockwise on the sky.
- T1 PASS: own chemical-equilibrium solver reproduces 72/79 (= 6 x 12/79) and the standard B = 28/79 (B - L) exactly.
- T2: route B (Majorana nu_R washout at T ~ 1e10 GeV) has the SAME sign as electroweak axiogenesis in all four flavour regimes - robust.
  Its transport coefficient is smaller than v286 assumed (c = 0.014-0.046, not 0.1): M1 ~ 5e10-3e11 GeV (sphalerons still active).
- T3: Gyre does not by itself fix sign(c_W) relative to c_gamma. Candidate principle P-light: "the twist couples to light only" (no
  Z-photon coupling) gives c_W/c_Y = tan^2 theta_W > 0, the same sign.
- T4 CONSISTENT: with P-light and same-sense slips (v232), positive beta goes with matter - both observed. A one-bit postdiction (50% prior);
  it could have failed. Kill line: a precise measurement of NEGATIVE beta kills route B with P-light.
To finish this thread: the user decides P-light (adopt -> route B becomes Gyre's matter-excess mechanism with a failable sign rule;
reject -> B2 stays accommodated with the sign undetermined), and whether a second, early slip is acceptable (v286 question).

## DECIDED (user, 10 Dec 2026 20:32, option 1): principle P-light ADOPTED (the twist couples to light only - no Z-photon coupling, c_W/c_Y = tan^2 theta_W) and a second, EARLY slip (T ~ 1e10 GeV, before recombination) accepted in the snowglobe picture. Route B is Gyre's matter-excess mechanism. B2 CLOSED.
Mechanism on record: one EARLY twist slip, same sense as the late one, at the washout freeze-out of the lightest Majorana nu_R
(M1 ~ 5e10-3e11 GeV, T ~ 1e10 GeV, weak sphalerons active) turns the slip's sense into the matter excess (wash-in type).
Inputs: M1 (within the seesaw range), the early slip's timing (a coincidence, within ~one Hubble time of washout freeze-out),
reheating above ~M1. Moratorium met: P-light carries a failable sign rule - beta > 0 (prediction 1 sharpened); a negative beta kills it.
Status: the SIZE of the matter excess is accommodated (timing and M1 chosen); its SIGN relative to the CMB rotation is predicted.
