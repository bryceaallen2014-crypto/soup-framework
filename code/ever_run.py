import numpy as np, json, ever, sys
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
use=('bao','cmb','sn')
def chi(alpha,wb,wc,xi):
    try:
        m=ever.EP(alpha,wb,wc,xi)
        if not m.ok: return 1e10,None
        return m.chi2(use),m
    except Exception: return 1e10,None
out={}
for alpha in [0.05,0.1,0.2,0.3,0.5,0.8,1.2]:
    res=[]
    for k in range(300):
        xi=rng.normal(size=ever.NX)
        c,m=chi(alpha,0.02248,0.1200,xi)
        if m is None: continue
        Oe=m.lam[0]/(ever.history.__defaults__ or 1) if False else None
        res.append((c,xi))
    res.sort(key=lambda r:r[0])
    best=[]
    for c,xi in res[:12]:
        f=lambda p: chi(alpha,p[0],p[1],xi)[0]
        r=minimize(f,[0.02248,0.1200],method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-3,'maxiter':120})
        c2,m=chi(alpha,r.x[0],r.x[1],xi)
        a=m.a; wr=2.469e-5*(1+0.2271*3.046); wm=r.x[0]+r.x[1]+0.000645
        Om_de=m.lam/(wr/a**4+wm/a**3+m.lam)
        zz=1/a-1
        best.append(dict(chi2=c2,h=m.h,wb=r.x[0],wc=r.x[1],OL0=m.ODE,early=float(np.max(np.abs(Om_de[zz>1100]))),
                         OL_hist=[float(np.interp(z,zz[::-1],Om_de[::-1])) for z in [0,0.5,1,2,5,1100,1e5]]))
    best.sort(key=lambda d:d['chi2'])
    if not best:
        print(alpha,'valid 0 (no realization gives a reasonable H0)',flush=True); out[alpha]=dict(n_valid=0); continue
    n=len(res); frac_ok=n/300
    out[alpha]=dict(n_valid=n,raw_chi2_pct=[float(np.percentile([r[0] for r in res],q)) for q in (5,50)] if n else None,best=best[:5])
    print(alpha,'valid',n,'best chi2 %.1f h %.3f OL0 %.3f early max|OmegaDE| %.3f'%(best[0]['chi2'],best[0]['h'],best[0]['OL0'],best[0]['early']),flush=True)
    for b in best[:5]: print('    chi2 %.1f  OmegaDE(z=0,.5,1,2,5,1100,1e5)='%b['chi2'],np.round(b['OL_hist'],3),flush=True)
json.dump(out,open('ever_%s.json'%(sys.argv[1] if len(sys.argv)>1 else 0),'w'),indent=1,default=float)
