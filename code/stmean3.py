"""v238d (see stmean3_predeclared.md)."""
import numpy as np, json
src=open("stmean.py").read().split("out = {")[0].replace("eps, m = 0.05, 0.2","eps, m = 0.03, 0.15"); exec(src)
from scipy.special import kv
def closed_q2(q2):
    w=np.sqrt(q2+0j); s=-1j*w
    if s.real<0: s=-s
    I=sum(wt[i]*taus[i]*K(taus[i])*taus[i]*kv(1,s*taus[i])/s for i in range(len(taus)))
    return pref*(-1+eps*4*np.pi*I)
print("tau_max check K(tau_max) =", K(tau_max))
R={}; D1={}
for eta in (0,1,2,3):
    R[eta]={}
    for d in (0.004,0.002,0.001):
        z=response(eta,d); R[eta][d]=z
        c=closed_q2((m*np.cosh(eta)+1j*d)**2-(m*np.sinh(eta))**2); D1[f"{eta}_{d}"]=float(abs(z-c)/abs(c))
        print(eta,d,z,D1[f"{eta}_{d}"],flush=True)
lim={e:2*R[e][0.001]-R[e][0.002] for e in R}
D2={e:float(abs(lim[e]-lim[0])/abs(lim[0])) for e in (1,2,3)}
out=dict(D1=D1,D2=D2,limit_rest=[lim[0].real,lim[0].imag],m2=m*m,D3_ratio=float(lim[0].real/m**2),
         D1_pass=bool(max(D1.values())<1e-3),D2_pass=bool(max(D2.values())<0.01),D3_pass=bool(abs(lim[0].real/m**2-1)<0.2))
json.dump(out,open("stmean3.json","w"),indent=1); print(json.dumps({k:v for k,v in out.items() if k!="D1"},indent=1)); print("max D1",max(D1.values()))
