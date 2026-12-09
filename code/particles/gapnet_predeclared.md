# Gap-network strings — pre-declared (2026-12-07)

Idea (Bryce): quarks live in the gaps between balls of the hexagonal sea. The gaps form a honeycomb
network (three arms at 120 deg). Strings can only run along gap-network arms.

Model: honeycomb graph, unit edge length. Gap nodes are terminals.
- QQbar energy  = sigma_g * (shortest graph path between the two gaps).
- 3Q energy     = sigma_g * (minimal graph Steiner tree joining the three gaps; exact for 3 terminals:
                  min over junction node v of d(v,a)+d(v,b)+d(v,c)).
- Continuum comparison (what lattice QCD measures): sigma_QQbar from E/R, sigma_3Q from E/L_Steiner(Euclidean).
- Sampling: random positions and orientations; QQbar separations R and 3Q triangles (random shapes with all
  angles < 120 deg) with sizes 20-60 edge lengths; 4000 samples each; fixed seed 7.

G1 (the test): kappa = <L_graphY / L_euclidSteiner> / <L_graphPath / R>.
   The network's apparent sigma_3Q/sigma_QQbar. Lattice value 1.00 (Takahashi et al.).
   PASS if 0.90 <= kappa <= 1.10. No adjustable parameters.
G2 (Y vs Delta): lattice prefers Y over Delta. On the network, Y/Delta energy ratio
   r_net = <L_graphY> / <0.5 * sum graph pair paths>, compared with the Euclidean r_eu computed the same way.
   PASS if |r_net/r_eu - 1| <= 0.05.
G3 (structural, not a test): junction angles on the network are 120 deg by construction. Recorded, not scored.
Anisotropy diagnostic (not scored): spread of L_graphPath/R vs direction.
