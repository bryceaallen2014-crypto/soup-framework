"""v274 (see quarkrun_predeclared.md): one-loop flavour-dependent running of quark mass ratios to the grain scale."""
import numpy as np, json
from scipy.integrate import solve_ivp
MZ=91.1876; mt=168.26; yt0=np.sqrt(2)*mt/246.22
Z=dict(u=1.23e-3,d=2.67e-3,s=53.16e-3,c=0.620,b=2.839,t=168.26)
k=1/(16*np.pi**2)
def rhs(t,y):
    g1,g2,g3,yt,lct,lbs=y   # lct = ln(m_t/m_c) shift, lbs = ln(m_b/m_s) shift
    return [k*41/6*g1**3, k*(-19/6)*g2**3, k*(-7)*g3**3,
            k*yt*(4.5*yt**2-8*g3**2-2.25*g2**2-17/12*g1**2), k*1.5*yt**2, -k*1.5*yt**2]
T=np.log(1.2e19/MZ)
sol=solve_ivp(rhs,[0,T],[0.357,0.652,1.221,yt0,0,0],dense_output=True,rtol=1e-10,atol=1e-12)
def Q(ms,neg=None):
    ms=np.asarray(ms,float); r=np.sqrt(ms)
    if neg is not None: r[neg]*=-1
    return ms.sum()/r.sum()**2
out={}
for mu in (MZ,1e3,1e10,2e16,1.2e19):
    g1,g2,g3,yt,lct,lbs=sol.sol(np.log(mu/MZ))
    up=[Z['u'],Z['c'],Z['t']*np.exp(lct)]; dn=[Z['d'],Z['s'],Z['b']*np.exp(lbs)]
    out[f"{mu:.3g}"]=dict(yt=float(yt),tc_factor=float(np.exp(lct)),bs_factor=float(np.exp(lbs)),
        Qu=[Q(up)]+[Q(up,i) for i in range(3)], Qd=[Q(dn)]+[Q(dn,i) for i in range(3)])
    print(f"{mu:.3g}", {kk:(np.round(v,4).tolist() if isinstance(v,list) else round(v,4)) for kk,v in out[f'{mu:.3g}'].items()})
g=out["1.2e+19"]; best=min(abs(q-2/3) for q in g["Qu"]+g["Qd"])
out["R1"]=dict(nearest_dev=best,grade="PASS" if best<0.01 else "FAIL"); print(out["R1"])
json.dump(out,open("quarkrun.json","w"),indent=1)
