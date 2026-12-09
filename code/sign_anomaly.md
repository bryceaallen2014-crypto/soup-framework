# Which helicity makes matter? Convention-free derivation (2026-12-07)
Purpose: settle the literature conflict flagged in v106 (Fujita-Kamada 2016 abstract: "negative helicity" -> matter;
Kamada-Long 2016: positive / "right-handed" -> matter) that the birefringence sign link (W1-W3) depends on.

Convention-free inputs (quantities whose sign does not depend on epsilon^{0123}, metric signature or helicity labels):
 I1 Magnetic helicity h = (1/V) integral A.B, with B = curl A, E = -dA/dt (temporal gauge): dh/dt = -2 <E.B>.
    (A.B and E.B are ordinary 3-vector dot products.)
 I2 Chiral anomaly, physical statement (Nielsen-Ninomiya, lowest-Landau-level argument): parallel E and B (E.B > 0) pump
    right-handed (spin along momentum) particles of either charge sign; rate per Weyl fermion of charge q:
    dn_R/dt = + q^2 <E.B> / (4 pi^2), dn_L/dt = - q^2 <E.B> / (4 pi^2)   (units with the coupling absorbed in q).
 I3 Standard Model hypercharges per generation (k_Y = 1): left-handed quark doublet Q: 6 states, Y = 1/6;
    right-handed u: 3 states, Y = 2/3; right-handed d: 3 states, Y = -1/3. Baryon number 1/3 per quark state.
Derivation:
 dB/dt = (1/3) [ - 6 (1/6)^2 + 3 (2/3)^2 + 3 (1/3)^2 ] <E.B> g'^2/(4 pi^2) per generation
       = (1/3)(3/2) <E.B> g'^2/(4 pi^2) = + <E.B> g'^2 / (8 pi^2) per generation.
 With I1: dB/dt = - N_g g'^2/(16 pi^2) dh/dt.
Result: baryons are produced when the helicity A.B DECREASES. A positive helicity (A.B > 0) that decays (as hypermagnetic
helicity does when it converts at the electroweak crossover) produces MATTER.
This reproduces Kamada-Long Eq. (1.2), Delta Q_B = - N_g (g'^2/16 pi^2) Delta H_Y, and their "right-handed" wording.
Fujita-Kamada write eta_B proportional to +dh/dt (their Eq. 3.9, with h = integral A.curl A, Eq. 2.2) and need negative h;
for a decaying |h| that is the opposite physical statement. The difference must sit in their anomaly-coefficient sign
convention (their footnote 6 says a sign "is chosen for later convenience"); not resolvable from their text alone, but the
convention-free derivation above sides with Kamada-Long.
Consequence for the model: W1 ("positive hypermagnetic helicity -> matter") holds on convention-free grounds.
The birefringence sign chain (sign_recheck S1-S5) is unchanged; its remaining dependencies are S3 (release in the same
sense as tying: a model assumption) and S5 (the sky convention beta > 0 = clockwise, Minami-Komatsu).
Caveat: I2's sign is the standard textbook statement; I have not re-derived it from the Dirac equation here.
