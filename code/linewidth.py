"""v270 (see linewidth_predeclared.md); units G = c = M = 1."""
import numpy as np, json
from scipy.optimize import brentq
al=4*np.log(3)
G=lambda a: 1.005*np.exp(-6.42+1.8*a**2+1.9*a**12-0.1*a**14)
kap=lambda a: np.sqrt(1-a**2)/(2*(1+np.sqrt(1-a**2)))
dw=lambda a: al*kap(a)/(8*np.pi)
zeta=lambda a: G(a)/dw(a); fabs=lambda a: min(1.0,np.pi/2*zeta(a))
grid=[0,0.3,0.5,0.6,0.7,0.8,0.85,0.9,0.93,0.95,0.97,0.99,0.999]
L1={str(a):dict(Gamma=G(a),spacing=dw(a),zeta=zeta(a),f_abs=fabs(a)) for a in grid}
a80=brentq(lambda a: np.pi/2*zeta(a)-0.2,0,0.999); a50=brentq(lambda a: np.pi/2*zeta(a)-0.5,0,0.999); aov=brentq(lambda a: zeta(a)-1,0,0.9999)
L3={k:dict(a=a,f_abs=fabs(a),decides=bool(fabs(a)<=0.2)) for k,a in (("3G binary, spins 0.8",0.8),("LISA EMRI a=0.9",0.9),("LISA EMRI a=0.99",0.99))}
out=dict(L1=L1,L2=dict(a_80=a80,a_50=a50,a_overlap=aov),L3=L3)
for a in grid: print(a, {k:round(v,4) for k,v in L1[str(a)].items()})
print(out["L2"]); print(L3)
json.dump(out,open("linewidth.json","w"),indent=1)
