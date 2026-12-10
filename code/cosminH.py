"""v267 (see cosminH_predeclared.md): Dec 6 rule W1 (code/gravity/left.py) applied to branch H's trit cell."""
import numpy as np, json
V0=1.1426e15; Vofmu=lambda m: V0*np.exp(6*np.pi**2*(m-1)); muofV=lambda V: 1+np.log(V/V0)/(6*np.pi**2)
lo,hi=muofV(1e-2),muofV(1.4e16); cell=4*np.log(3)
R={"window":[lo,hi]}
for pk,phi in {"hex (branch H)":np.pi/(2*np.sqrt(3)),"square":np.pi/4,"random":0.867}.items():
    m=cell*phi/np.pi; V=Vofmu(m); R[pk]=dict(mu=m,V14_GeV=V,allowed=bool(lo<=m<=hi),factor_over_Bmode=V/1.4e16)
R["phi_max_allowed_for_trits"]=hi*np.pi/cell
R["H1"]="PASS" if R["hex (branch H)"]["allowed"] else "FAIL"
R["H2"]="FAIL" if not (R["square"]["allowed"] or R["random"]["allowed"]) else "some pass"
for k,v in R.items(): print(k,v)
json.dump(R,open("cosminH.json","w"),indent=1,default=float)
