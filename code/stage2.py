import numpy as np, json, math
from scipy.integrate import quad
src=open('fold.py').read().split("kink=lambda")[0]
exec(src)
c=json.load(open('chain.json')); s_set=c['s_set']; Tset=c['T_set_GeV']
gf=0.0998*s_set; cl=0.5
kink=lambda cc: 4*np.arctan(np.exp((x-cc)/l)); one=kink(M/2-12)+kink(M/2+12)
pos=np.arange(M+1)+0.5; D=np.abs(pos[:,None]-pos[None,:])
def solve(t):
    a_link,a_site,E,grad,parts,full=setup(4*np.pi); xs=one.copy()
    mask=(D<=cl*t)|(D<0.75)  # own grain always (self term reaches instantly? declared: only within c t; self at distance 0 -> include when t>=0)
    mask=(D<=cl*t)
    Dm=np.maximum(D,0.5)
    for it in range(8):
        xs,E0=relax(E,grad,full,xs)
        el,es,d=parts(xs); e=el+0.5*(es[:-1]+es[1:])
        Phi=-gf*((e[None,:]/Dm)*mask).sum(1)
        a_link[:]=np.minimum(3.0,1-2*Phi); a_site[:]=np.concatenate([[a_link[0]],0.5*(a_link[:-1]+a_link[1:]),[a_link[-1]]])
    xs,E0=relax(E,grad,full,xs); _,_,d=parts(xs)
    alive=(E0>=0.5*71.918) and (np.abs(d).max()<np.pi)
    if not alive: return 0.0,float(a_link.max()),False
    cand=np.arange(70,130)[np.argsort(-d[70:130])[:8]]; best=1e9
    for j in cand:
        xx=xs.copy(); Emax=-1e9
        for ph in np.linspace(d[j],np.pi,25):
            xx,Ej=relax(E,grad,full,xx,fix=(int(j),ph)); Emax=max(Emax,Ej)
        best=min(best,Emax-E0)
    return float(best),float(a_link.max()),True
ts=[0,4,8,12,16,24,32,48,64,96]; Bt=[]
for t in ts:
    b,am,alive=solve(t); Bt.append(b); print(t,round(b,3),round(am,3),alive,flush=True)
MP=1.22e19; gs=106.75; H=1.66*math.sqrt(gs)*Tset**2/MP; t0=1/(2*H)
tsP=np.array(ts,float); BtA=np.array(Bt)
T=lambda t: Tset*math.sqrt(t0/(t0+t))
Bof=lambda t: float(np.interp(t*MP,tsP,BtA))
G=lambda t: T(t)*math.exp(-Bof(t)*Tset/T(t))
I=quad(G,0,96/MP,limit=600,points=[x/MP for x in ts])[0]+quad(G,96/MP,4000*t0,limit=800)[0]
eta=3.42e-5*(1-math.exp(-I))*2.466
half=Bt[0]-(Bt[0]-Bt[-1])/2; th=None
for i in range(1,len(ts)):
    if Bt[i]<=half: th=ts[i-1]+(ts[i]-ts[i-1])*(Bt[i-1]-half)/(Bt[i-1]-Bt[i]); break
out=dict(t_planck=ts,B=Bt,I=I,eta=eta,ratio_to_obs=eta/6.1e-10,S1='PASS' if 2.0e-10<=eta<=1.8e-9 else 'FAIL',S2_half_time_tP=th)
print(json.dumps(out,indent=1)); json.dump(out,open('stage2.json','w'),indent=1)
