import numpy as np, json
from scipy.optimize import minimize
K=20.46; U=1.0; M=200
def energy_parts(th_full,a_link,a_site):
    d=np.diff(th_full)
    el=(K/a_link)*(1-np.cos(d)); es=U*a_site*(1-np.cos(th_full))
    return el,es
def make(c):
    a_link=np.ones(M+1); a_site=np.ones(M+2)
    def E(th_in,hold=None):
        th=np.concatenate([[0.0],th_in,[4*np.pi]])
        el,es=energy_parts(th,a_link,a_site)
        return el.sum()+es.sum()
    def grad(th_in):
        th=np.concatenate([[0.0],th_in,[4*np.pi]]); d=np.diff(th)
        gl=(K/a_link)*np.sin(d)   # dE/d(d_i)
        g=np.zeros(M)
        g+= gl[:-1]-gl[1:]
        g+= U*a_site[1:-1]*np.sin(th_in)
        return g
    return a_link,a_site,E,grad
def relax(E,grad,x0,fix=None):
    if fix is None:
        r=minimize(E,x0,jac=grad,method='L-BFGS-B',options=dict(maxiter=20000,gtol=1e-10)); return r.x,r.fun
    j,phi=fix   # hold link j: theta_{j+1}-theta_j = phi ; link j between full-index j and j+1 -> inner indices
    # parametrise: inner vector with one constraint, enforce by penalty (stiff)
    Pk=1e5
    def Ep(x):
        th=np.concatenate([[0.0],x,[4*np.pi]]); return E(x)+Pk*(th[j+1]-th[j]-phi)**2
    def gp(x):
        th=np.concatenate([[0.0],x,[4*np.pi]]); g=grad(x).copy(); dv=2*Pk*(th[j+1]-th[j]-phi)
        if 1<=j+1<=M: g[j]+=dv
        if 1<=j<=M: g[j-1]-=dv
        return g
    r=minimize(Ep,x0,jac=gp,method='L-BFGS-B',options=dict(maxiter=20000,gtol=1e-10)); return r.x,E(r.x)
x=np.arange(1,M+1)
l=np.sqrt(K/U)
x0=4*np.arctan(np.exp((x-M/2+12)/l))+4*np.arctan(np.exp((x-M/2-12)/l))
res={}
for c in (0,1,-1):
    a_link,a_site,E,grad=make(c)
    xs=x0.copy()
    for it in range(6):
        xs,E0=relax(E,grad,xs)
        th=np.concatenate([[0.0],xs,[4*np.pi]]); el,es=energy_parts(th,a_link,a_site)
        if c==0: break
        e_link=el+0.5*(es[:-1]+es[1:])
        a_link[:]=np.maximum(0.2,1+c*e_link/K); a_site[:]=np.concatenate([[a_link[0]],0.5*(a_link[:-1]+a_link[1:]),[a_link[-1]]])
    xs,E0=relax(E,grad,xs)
    th=np.concatenate([[0.0],xs,[4*np.pi]]); d=np.diff(th)
    cand=np.argsort(-d)[:8]
    best=None
    for j in cand:
        phis=np.linspace(d[j],np.pi,25); xx=xs.copy(); Emax=-1e9
        for ph in phis:
            xx,Ej=relax(E,grad,xx,fix=(int(j),ph)); Emax=max(Emax,Ej)
        bar=Emax-E0
        if best is None or bar<best[1]: best=(int(j),float(bar))
    # where are the kinks / widths
    w=int((d>0.05).sum())
    res[c]=dict(E_knot=float(E0),barrier=best[1],B=best[1]/U,slip_link=best[0],max_link_twist=float(d.max()),
               grains_with_twist_gt_0p05=w,a_range=[float(a_link.min()),float(a_link.max())])
    print(c,res[c],flush=True)
B0=res[0]['B']
out=dict(runs=res,O1='PASS' if 11.3<=B0<=13.3 else 'FAIL',
 O2={str(c):dict(B=res[c]['B'],shift=res[c]['B']-B0,in_window=bool(11.3<=res[c]['B']<=13.3)) for c in (1,-1)},
 bias_c0=3.42e-5*np.exp(-B0))
print(json.dumps({k:v for k,v in out.items() if k!='runs'},indent=1)); json.dump(out,open('onemodel.json','w'),indent=1)
