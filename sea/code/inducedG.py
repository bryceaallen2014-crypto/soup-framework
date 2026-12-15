# SEA-T10: induced gravity from passing dips (pre-registered in sea/inducedG_predeclared.md)
import math
lg_over_lP=2.096
N_req=12*math.pi*lg_over_lP**2
def neff(scal,weyl,vec): return scal*1+weyl*1-4*vec
prim=neff(4,48,12)
no_nuR=neff(4,45,12)
conf=neff(0,48,12)
print(f"N_req = 12 pi (l_grain/l_P)^2 = {N_req:.1f}")
for name,n in [("primary (SM + 3 nu_R, minimal Higgs)",prim),("secondary: no nu_R",no_nuR),("secondary: conformal Higgs",conf)]:
    if n>0:
        r=n/N_req; print(f"{name}: N_eff = {n}, N_eff/N_req = {r:.4f}, predicted G / measured G = {1/r:.1f}")
    else:
        print(f"{name}: N_eff = {n} -> no (or repulsive) induced gravity")
r=prim/N_req
print("VERDICT:", "PASS" if (prim>0 and 1/3<=r<=3) else "FAIL")
# what would be needed
print(f"extra net +1 fields needed beyond SM: {N_req-prim:.0f}")
