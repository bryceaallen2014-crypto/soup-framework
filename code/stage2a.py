import numpy as np, json, math
from scipy.integrate import quad
src=open('chain.py').read().split("lo,hi=1e-4,1.0")[0]
exec(src)
c=json.load(open('chain.json')); s_set=c['s_set']; Tset=c['T_set_GeV']
# barrier vs fold fraction: scale gravity by f -> equivalent s = s_set*f in barrier()
Bf={}
for f in (0.0,0.25,0.5,0.75,1.0):
    b,am=barrier(s_set*f if f>0 else 1e-9); Bf[f]=float(b); print(f,b,am,flush=True)
fs=np.array(sorted(Bf)); Bs=np.array([Bf[f] for f in fs])
MP=1.22e19; gs=106.75; H=1.66*math.sqrt(gs)*Tset**2/MP; t0=1/(2*H); tc=52/MP
T=lambda t: Tset*math.sqrt(t0/(t0+t))
fr=lambda t: min(1.0,t/tc)
Eb=lambda t: float(np.interp(fr(t),fs,Bs))*Tset
G=lambda t: T(t)*math.exp(-Eb(t)/T(t))
I=quad(G,0,tc,limit=400)[0]+quad(G,tc,2000*t0,limit=800)[0]
P=1-math.exp(-I); eta=3.42e-5*P*2.466
out=dict(B_vs_fold=Bf,I=I,P=P,eta=eta,ratio_to_obs=eta/6.1e-10,S1='PASS' if 6.1e-10/3<=eta<=6.1e-10*3 else 'FAIL',
 previous_fixed_fold_eta=3.164e-9)
print(json.dumps(out,indent=1)); json.dump(out,open('stage2a.json','w'),indent=1)
