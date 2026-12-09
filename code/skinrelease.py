"""v175: knot released from biaxial skin stretch a = 1.5 into the bulk; splash fraction."""
import numpy as np, json
exec(open('onemodel.py').read().split("res={}")[0])
a=1.5
alS,asS,ES,gS=make(0); alS[:]=1.0; asS[:]=a**2          # skin: links K, sites U a^2
xs,_=relax(ES,gS,x0.copy()); xs,_=relax(ES,gS,xs)
alB,asB,EB,gB=make(0)                                    # bulk: links K, sites U
xe,_=relax(EB,gB,x0.copy()); xe,Eeq=relax(EB,gB,xe)
dE=EB(xs)-Eeq
def width(t): full=np.concatenate([[0.0],t,[4*np.pi]]); return int((np.diff(full)>0.05).sum())
damp=np.zeros(M); damp[:30]=0.5; damp[-30:]=0.5
th=xs.copy(); v=np.zeros(M); dt=0.02; f=-gB(th); lost=0.0; maxd=0.0
for n in range(int(300/dt)):
    v+=0.5*dt*f; th+=dt*v; f=-gB(th); v+=0.5*dt*f
    lost+=dt*np.sum(damp*v*v); v*=np.exp(-damp*dt)
    full=np.concatenate([[0.0],th,[4*np.pi]]); maxd=max(maxd,np.diff(full).max())
frac=lost/Eeq
verdict='PASS' if frac<=0.06 else ('FAIL' if frac>0.10 else ('PARTIAL' if frac<=0.097 else 'FAIL'))
out=dict(E_bulk_relaxed=float(Eeq),E_skin_profile_in_bulk=float(EB(xs)),static_release=float(dE),splash=float(lost),
 fraction=float(frac),S2_ratio=float(lost/dE),S2=bool(abs(lost/dE-1)<=0.15),S3=bool(maxd<np.pi),max_twist=float(maxd),
 widths=dict(skin=width(xs),bulk=width(xe)),verdict=verdict)
print(json.dumps(out,indent=1)); json.dump(out,open('skinrelease.json','w'),indent=1)
