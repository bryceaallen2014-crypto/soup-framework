import numpy as np, json
from scipy.optimize import minimize
K=20.46; U=1.0; M=200; gfac=0.1995/2
l=np.sqrt(K/U); x=np.arange(1,M+1)
def setup(Tend):
    a_link=np.ones(M+1); a_site=np.ones(M+2)
    def full(xin): return np.concatenate([[0.0],xin,[Tend]])
    def E(xin):
        th=full(xin); d=np.diff(th); return ((K/a_link)*(1-np.cos(d))).sum()+(U*a_site*(1-np.cos(th))).sum()
    def grad(xin):
        th=full(xin); d=np.diff(th); gl=(K/a_link)*np.sin(d); g=gl[:-1]-gl[1:]; g=g+U*a_site[1:-1]*np.sin(xin); return g
    def parts(xin):
        th=full(xin); d=np.diff(th); return (K/a_link)*(1-np.cos(d)), U*a_site*(1-np.cos(th)), d
    return a_link,a_site,E,grad,parts,full
def relax(E,grad,full,x0,fix=None):
    if fix is None:
        r=minimize(E,x0,jac=grad,method='L-BFGS-B',options=dict(maxiter=30000,gtol=1e-10)); return r.x,r.fun
    j,phi=fix; Pk=1e5
    def Ep(xx): th=full(xx); return E(xx)+Pk*(th[j+1]-th[j]-phi)**2
    def gp(xx):
        th=full(xx); g=grad(xx).copy(); dv=2*Pk*(th[j+1]-th[j]-phi)
        if 1<=j+1<=M: g[j]+=dv
        if 1<=j<=M: g[j-1]-=dv
        return g
    r=minimize(Ep,x0,jac=gp,method='L-BFGS-B',options=dict(maxiter=30000,gtol=1e-10)); return r.x,E(r.x)
def run(x0,Tend,gravity,target_range):
    a_link,a_site,E,grad,parts,full=setup(Tend); xs=x0.copy()
    pos=np.arange(M+1)+0.5
    for it in range(6 if gravity else 1):
        xs,E0=relax(E,grad,full,xs)
        if not gravity: break
        el,es,_=parts(xs); e=el+0.5*(es[:-1]+es[1:])
        D=np.abs(pos[:,None]-pos[None,:]); D=np.maximum(D,0.5)
        Phi=-gfac*(e[None,:]/D).sum(1)
        a_link[:]=np.minimum(3.0,1-2*Phi); a_site[:]=np.concatenate([[a_link[0]],0.5*(a_link[:-1]+a_link[1:]),[a_link[-1]]])
    xs,E0=relax(E,grad,full,xs)
    _,_,d=parts(xs)
    lo,hi=target_range; idx=np.arange(lo,hi); cand=idx[np.argsort(-d[lo:hi])[:8]]
    best=None
    for j in cand:
        xx=xs.copy(); Emax=-1e9
        for ph in np.linspace(d[j],np.pi,25):
            xx,Ej=relax(E,grad,full,xx,fix=(int(j),ph)); Emax=max(Emax,Ej)
        if best is None or Emax-E0<best[1]: best=(int(j),float(Emax-E0))
    return dict(B=best[1]/U,slip_link=best[0],a_max=float(a_link.max()),a_min=float(a_link.min()),E_knot=float(E0))
kink=lambda c: 4*np.arctan(np.exp((x-c)/l))
one=kink(M/2-12)+kink(M/2+12)
res={}
res['single_nofold']=run(one,4*np.pi,False,(70,130)); print(res['single_nofold'],flush=True)
res['single_fold']=run(one,4*np.pi,True,(70,130)); print(res['single_fold'],flush=True)
c1,c2=M/2-15,M/2+15   # two knots 30 grains apart
two=kink(c1-6)+kink(c1+6)+kink(c2-6)+kink(c2+6)
res['pair_fold']=run(two,8*np.pi,True,(int(c1-20),int(c1+3))); print(res['pair_fold'],flush=True)
res['pair_nofold']=run(two,8*np.pi,False,(int(c1-20),int(c1+3))); print(res['pair_nofold'],flush=True)
B=res['single_fold']['B']
out=dict(runs=res,G1='PASS' if 11.3<=B<=13.3 else 'FAIL',bias_single_fold=3.42e-5*np.exp(-B),
 G2_crease_shift=res['pair_fold']['B']-B, G2_nofold_pair_shift=res['pair_nofold']['B']-res['single_nofold']['B'])
print(json.dumps({k:v for k,v in out.items() if k!='runs'},indent=1)); json.dump(out,open('fold.json','w'),indent=1)
