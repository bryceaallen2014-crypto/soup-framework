"""v238c POST HOC (not counted): C2 recomputed with the sign matching the code's convention, q^2 = (m cosh eta + i delta)^2 - (m sinh eta)^2."""
import numpy as np, json
src=open("stmean.py").read().split("out = {")[0]; exec(src)
from scipy.special import kv
def closed_q2(q2):
    w=np.sqrt(q2+0j); s=-1j*w
    if s.real<0: s=-s
    I=sum(wt[i]*taus[i]*K(taus[i])*taus[i]*kv(1,s*taus[i])/s for i in range(len(taus)))
    return pref*(-1+eps*4*np.pi*I)
prev=json.load(open("stmean.json")); new={0:complex(0.04549450557204168,0.008896059814644332),1:complex(0.04538480560303833,0.00922209789132527),2:complex(0.04493565121401689,0.010547353178634117),3:complex(0.04365112223639847,0.014252707927345176)}
out={}
for eta in (1,2,3):
    for d in ("0.005","0.0025","0.00125"):
        z=new[eta] if d=="0.00125" else complex(*prev["boosted"][str(eta)][d])
        q2=(m*np.cosh(eta)+1j*float(d))**2-(m*np.sinh(eta))**2
        c=closed_q2(q2); out[f"{eta}_{d}"]=float(abs(z-c)/abs(c))
# sanity: eta=0 at delta reproduces closed(delta)
print(json.dumps(out,indent=1)); json.dump(out,open("stmean2_posthoc.json","w"),indent=1)
