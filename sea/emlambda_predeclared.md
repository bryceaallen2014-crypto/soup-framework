# SEA-T4 emlambda - do electrostatic quantities set our patch (Lambda)? (S5, user: "electrostatics set the patch size")

Pre-registered 13 Dec 2026 (16:58 CT), before any member of the family is computed in this session.
Disclosure of prior exposure: Beck (2009) proposed Lambda = G^2 (m_e/alpha)^6 / hbar^4 and reported agreement with observation; in
the one-tension brainstorm (16:42) Zel'dovich's form needed a mass of ~39 MeV, and m_e/alpha = 70 MeV, so I expect the Beck member
to land within a factor of a few. This test asks whether that is significant given the trials.

## Form (fixed)
Lambda_pred = f x G^2 m^6 / hbar^4 (units m^-2 when m is a mass in kg), f in {1, 8 pi} (8 pi = Zel'dovich's energy-density form
converted with Lambda = 8 pi G rho / c^4).
## Family A (the user's claim - electrostatics only): m = m_e alpha^k, k = -2, -1, 0, 1, 2. With f: 10 trials.
## Family B (context, not scored): m in {m_e, m_mu, m_pi+, m_p} x alpha^k, k = -2..2, f in {1, 8 pi}: 40 trials.
## Observed: Lambda = 3 Omega_L H0^2 / c^2, Omega_L 0.685, H0 67.4 km/s/Mpc (Planck 2018) = ~1.09e-52 m^-2 (+-~3%).

## Criteria
- Hit: |log10(Lambda_pred / Lambda_obs)| <= log10(2) (within a factor 2; a factor 2 in Lambda is 12% in m).
- P_chance (family A): probability that a target drawn log-uniformly over the span of the family's predictions (min/2 to max*2)
  lands within a factor 2 of at least one member (exact union of windows).
- Verdict: HIT-SIGNIFICANT if a family-A member hits and P_chance < 5%; HIT-NOT-SIGNIFICANT if a hit but P_chance >= 5%;
  MISS if none. Even HIT-SIGNIFICANT means only "a known coincidence, re-found; worth deriving": it becomes a Sea claim only with
  a derivation of why the electron's electrostatic mass sets the patch.
No criterion will be changed after computing.
