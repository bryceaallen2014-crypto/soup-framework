# SEA-T12: quadratic (n=2) Lorentz-violation bounds vs the grain. E_QG,2 = 1/sqrt(delta) for E^2 = p^2 + m^2 + delta E^4.
import math
E_Pl=1.22089e19; E_g=E_Pl/2.096; r10=math.sqrt(10)
def verdict(R): return "PASS" if R>=r10 else ("MARGINAL" if R>=1/r10 else "FAIL")
rows=[("neutrinos, superluminal, flavour-universal (Borriello+ 2013, PeV nu, nu->nu e+e-)", 1e-4*E_Pl),
      ("neutrinos, flavour-DEPENDENT (IceCube 2022 Nat.Phys., c6_tautau < 3e-42 GeV^-2)", 1/math.sqrt(3e-42)),
      ("hadrons, superluminal (Auger JCAP 2022, delta_had,2 < 1e-57 eV^-2, 5 sigma)", 1/math.sqrt(1e-57)/1e9),
      ("photons, subluminal (Auger JCAP 2022, delta_gamma,2 > -1e-58 eV^-2)", 1/math.sqrt(1e-58)/1e9)]
print(f"E_grain = {E_g:.2e} GeV")
for name,b in rows:
    R=E_g/b; print(f"{name}\n   bound E_QG2 > {b:.2e} GeV = {b/E_Pl:.2g} E_Pl ; R = {R:.3g} ; allowed |xi| < {R*R:.2g} -> {verdict(R)}")
