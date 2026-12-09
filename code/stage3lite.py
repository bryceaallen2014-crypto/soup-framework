# NOT pre-registered: quick robustness of the Stage 2 pass (how much does eta move under reasonable alternatives?)
import json, math, numpy as np
from scipy.integrate import quad
s2=json.load(open('stage2.json')); c=json.load(open('chain.json'))
Tset=c['T_set_GeV']; MP=1.22e19; gs=106.75; H=1.66*math.sqrt(gs)*Tset**2/MP; t0=1/(2*H)
def eta_of(ts,Bt,attempt=1.0,nK=2.466):
    tsP=np.array(ts,float); B=np.array(Bt)
    T=lambda t: Tset*math.sqrt(t0/(t0+t)); Bo=lambda t: float(np.interp(t*MP,tsP,B))
    G=lambda t: attempt*T(t)*math.exp(-Bo(t)*Tset/T(t))
    I=quad(G,0,ts[-1]/MP,limit=600,points=[x/MP for x in ts])[0]+quad(G,ts[-1]/MP,4000*t0,limit=800)[0]
    return 3.42e-5*(1-math.exp(-I))*nK
base=eta_of(s2['t_planck'],s2['B'])
out={'base':base/6.1e-10}
for a in (0.3,3.0): out[f'attempt x{a}']=eta_of(s2['t_planck'],s2['B'],attempt=a)/6.1e-10
out['knots/photon 4.1 (one per Planck volume, v103)']=eta_of(s2['t_planck'],s2['B'],nK=4.105)/6.1e-10
# self term excluded (gravity from own grain not felt): recompute B(t)
src=open('stage2.py').read().split("ts=[0,4")[0].replace("mask=(D<=cl*t)\n","mask=(D<=cl*t)&(D>0)\n")
exec(src)
ts=[0,4,8,12,16,24,32,48]; Bt=[solve(t)[0] for t in ts]
out['no self-gravity term']=eta_of(ts,Bt)/6.1e-10; out['no-self B(t)']=Bt
print(json.dumps(out,indent=1)); json.dump(out,open('stage3lite.json','w'),indent=1)
