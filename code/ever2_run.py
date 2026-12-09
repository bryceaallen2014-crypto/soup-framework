import numpy as np, json, sys, ever2
from scipy.optimize import minimize
alpha,mu,N,seed=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
rng=np.random.default_rng(seed); L=ever2.chol(alpha,mu)
use=('bao','cmb','sn')
def chi(G,wb,wc):
    try:
        m=ever2.EP2(G,wb,wc); return (m.chi2(use),m) if m.ok else (1e10,None)
    except Exception as e: return 1e10,None
res=[]
for k in range(N):
    G=L@rng.normal(size=len(ever2.X)); c,m=chi(G,0.02248,0.12)
    res.append((c,G))
res.sort(key=lambda r:r[0]); raw=np.array([r[0] for r in res])
best=[]
for c,G in res[:10]:
    r=minimize(lambda p: chi(G,*p)[0],[0.02248,0.12],method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-3,'maxiter':100})
    c2,m=chi(G,*r.x)
    if m is None: continue
    zz=np.exp(-ever2.X)-1; Od=np.tanh(G)
    best.append(dict(chi2=c2,h=m.h,wb=r.x[0],wc=r.x[1],bao=m.chi2_bao(),cmb=m.chi2_cmb(),sn=m.chi2_sn(),
        Ode_z=[float(np.interp(z,zz[::-1],Od[::-1])) for z in [0,0.5,1,2,5,1100,1e5,1e8]]))
best.sort(key=lambda d:d['chi2'])
out=dict(alpha=alpha,mu=mu,N=N,valid=int((raw<1e9).sum()),raw_pct=[float(np.percentile(raw[raw<1e9],q)) for q in (1,5,50)],best=best)
json.dump(out,open('ever2_%g_%g_%d.json'%(alpha,mu,seed),'w'),indent=1)
print(alpha,mu,'valid',out['valid'],'raw chi2 1/5/50%%',np.round(out['raw_pct'],1))
for b in best[:5]: print('  chi2 %.1f (bao %.1f cmb %.1f sn %.1f) h %.3f  Ode(z=0,.5,1,2,5,1100,1e5,1e8)='%(b['chi2'],b['bao'],b['cmb'],b['sn'],b['h']),np.round(b['Ode_z'],2))
