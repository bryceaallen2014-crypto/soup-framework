# CORRECTION run (not a new registered test): v115-v120 searched slip links only in 70-130, but the two kinks relax
# outward to ~66 and ~133, so the kink cores were missed. Recompute B(s) and B(fold fraction) with candidates chosen
# from the whole chain (largest link twists), same everything else.
import json, math, numpy as np
from scipy.integrate import quad
exec(open('dbg5.py').read().split("gf=0.09975*0.16386")[0])
def Bat(gf,mask):
    a_link,a_site,E,grad,parts,full=mk(); xs=one.copy()
    for it in range(8 if gf>0 else 1):
        xs,E0=relax(E,grad,full,xs); el,es,d=parts(xs); e=el+0.5*(es[:-1]+es[1:])
        if gf>0:
            Phi=-gf*((e[None,:]/Dm)*mask).sum(1); a_link[:]=np.minimum(3.0,1-2*Phi); a_site[:]=np.concatenate([[a_link[0]],0.5*(a_link[:-1]+a_link[1:]),[a_link[-1]]])
    xs,E0=relax(E,grad,full,xs); _,_,d=parts(xs)
    if E0<0.5*Enf or np.abs(d).max()>=np.pi: return None
    best=1e9
    for j in np.argsort(-d)[:6]:
        xx=xs.copy(); Emax=-1e9
        for ph in np.linspace(d[j],np.pi,41):
            xx,Ej=relax(E,grad,full,xx,fix=(int(j),ph)); Emax=max(Emax,Ej)
        best=min(best,Emax-E0)
    return float(best)
s_set=0.1638617312722681; full_mask=np.ones_like(D,bool)
scan={}
for f in (1.0,0.8,0.6,0.4,0.2,0.1,0.05,0.02):
    scan[f]=Bat(0.09975*s_set*f,full_mask); print('s/s_set',f,scan[f],flush=True)
ts=[0,4,8,12,16,24,32,48]; Bt=[Bat(0.09975*s_set,(D<=0.5*t)) for t in ts]; print('retarded B(t)',Bt,flush=True)
MP=1.22e19; gs=106.75; Tset=s_set*2.4e18; H=1.66*math.sqrt(gs)*Tset**2/MP; t0=1/(2*H)
tsP=np.array(ts,float); B=np.array([b if b is not None else 0.0 for b in Bt])
T=lambda t: Tset*math.sqrt(t0/(t0+t)); Bo=lambda t: float(np.interp(t*MP,tsP,B))
G=lambda t: T(t)*math.exp(-Bo(t)*Tset/T(t))
I=quad(G,0,48/MP,limit=600,points=[v/MP for v in ts])[0]+quad(G,48/MP,4000*t0,limit=800)[0]
eta=3.42e-5*(1-math.exp(-I))*2.466
out=dict(B_vs_s_fraction=scan,retarded_B_t=Bt,I=I,eta=eta,ratio_to_obs=eta/6.1e-10)
print(json.dumps(out,indent=1)); json.dump(out,open('correct115.json','w'),indent=1)
