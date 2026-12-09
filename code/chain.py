import numpy as np, json, math
src=open('fold.py').read().split("kink=lambda")[0]
exec(src)
kink=lambda c: 4*np.arctan(np.exp((x-c)/l))
one=kink(M/2-12)+kink(M/2+12)
E_nofold=71.918
def state(s):
    global gfac
    gfac=0.0998*s
    a_link,a_site,E,grad,parts,full=setup(4*np.pi); xs=one.copy(); pos=np.arange(M+1)+0.5
    for it in range(8):
        xs,E0=relax(E,grad,full,xs)
        el,es,d=parts(xs); e=el+0.5*(es[:-1]+es[1:])
        D=np.maximum(np.abs(pos[:,None]-pos[None,:]),0.5); Phi=-gfac*(e[None,:]/D).sum(1)
        a_link[:]=np.minimum(3.0,1-2*Phi); a_site[:]=np.concatenate([[a_link[0]],0.5*(a_link[:-1]+a_link[1:]),[a_link[-1]]])
    xs,E0=relax(E,grad,full,xs); _,_,d=parts(xs)
    alive=(E0>=0.5*E_nofold) and (np.abs(d).max()<np.pi)
    return alive,xs,E,grad,full,parts,E0,float(a_link.max())
def barrier(s):
    alive,xs,E,grad,full,parts,E0,amax=state(s)
    if not alive: return None,amax
    _,_,d=parts(xs); cand=np.arange(70,130)[np.argsort(-d[70:130])[:8]]; best=1e9
    for j in cand:
        xx=xs.copy(); Emax=-1e9
        for ph in np.linspace(d[j],np.pi,25):
            xx,Ej=relax(E,grad,full,xx,fix=(int(j),ph)); Emax=max(Emax,Ej)
        best=min(best,Emax-E0)
    return best,amax
lo,hi=1e-4,1.0
assert state(lo)[0] and not state(hi)[0]
for _ in range(16):
    m=math.sqrt(lo*hi)
    if state(m)[0]: lo=m
    else: hi=m
s_set=lo; B_set,amax=barrier(s_set)
T_set=s_set*2.4e18
MP=1.22e19; gs=106.75; H=1.66*math.sqrt(gs)*T_set**2/MP; ratio=T_set/H
nu,z=0.6717,2.0; xi=max(ratio**(nu/(1+z*nu)),1.0); nK=xi**-3/(2*1.2020569/math.pi**2)
bias=3.42e-5*math.exp(-B_set); eta=bias*nK
scan=[]
for f in (0.8,0.6,0.4,0.2,0.1,0.05,0.02,0.01):
    b,am=barrier(s_set*f); scan.append(dict(s=s_set*f,T_GeV=s_set*f*2.4e18,B=b,a_max=am)); print(scan[-1],flush=True)
out=dict(s_set=s_set,T_set_GeV=T_set,B_set=B_set,a_max_at_set=amax,bias=bias,tauQ_over_tau0=ratio,xi_hat_T=xi,
 knots_per_photon=nK,eta_pred=eta,eta_obs=6.1e-10,ratio_to_obs=eta/6.1e-10,
 verdict='PASS' if 6.1e-10/3<=eta<=6.1e-10*3 else 'FAIL',scan=scan)
print(json.dumps({k:v for k,v in out.items() if k!='scan'},indent=1)); json.dump(out,open('chain.json','w'),indent=1)
