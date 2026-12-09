# Pre-declared throat tests (2026-12-04, before computing)
Electron as a throat: in the same medium as the knot test (unit field n; Ranada light = quartic term; stiffness = quadratic
term), a charged throat is a point where n points radially outward ("hedgehog"); its core is the opening to the 2D sea.
T1 Charge: flux of the Ranada field strength F = n.(d n x d n) through spheres of radius 0.5-3.5 around it, in units of
   4 pi, is exactly 1 at every radius (to grid accuracy, 1%).  PASS if within 1% at all radii.
T2 Isolated stability: total energy inside radius R stays finite as R grows (light term) AND the stiffness term does
   not add energy growing with R. PASS if the energy outside the core converges. If it grows linearly with R, the throat is
   confined (pulled toward an antithroat by a constant force); compute that force for stiffness at the free-medium scale
   (energy density m_f^2 |grad n|^2, m_f = 2.28 meV) and compare with Coulomb-law tests.
T3 Neutral throat for the neutrino: does a neutral (zero net winding) throat exist with topological protection?
   PASS if one exists; then its balance against the free medium would be computed.
