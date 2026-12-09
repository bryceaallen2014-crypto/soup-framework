import numpy as np, sys, json, cosmo
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import minimize
X=np.linspace(np.log(1/1201),0,300)
def chol(s,mu):
    D=X[:,None]-X[None,:]; return np.linalg.cholesky(s**2*np.exp(-mu*D**2/2)+1e-9*np.eye(len(X)))
class J(cosmo.Model):
    def __init__(self,p,eps):
        h,wb,wc=p; self.kind='jit'; self.h,self.ob,self.oc=h,wb,wc
        self.Om=(wb+wc+0.000645)/h**2; self.Or=cosmo.omega_r(h); self.ODE=1-self.Om-self.Or; self.ok=True
        z=np.concatenate([np.linspace(0,3,600),np.geomspace(3.01,1200,600)])
        e=np.interp(np.log(1/(1+z)),X,eps)
        self.de=self.ODE*(1+e)/(1+eps[-1]); self.zg=z
        E2=self.Or*(1+z)**4+self.Om*(1+z)**3+self.de
        if np.any(E2<=0): self.ok=False; return
        self.E=np.sqrt(E2); chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
p0=[0.6846383866771368,0.02248219027086632,0.1200175069346801]
out={}
for s in [0.02,0.05,0.1,0.2,0.4]:
    L=chol(s,1.0); rng=np.random.default_rng(int(s*1000))
    res=[]
    for k in range(800):
        eps=L@rng.normal(size=len(X)); m=J(p0,eps); res.append((m.chi2() if m.ok else 1e10,eps))
    res.sort(key=lambda r:r[0])
    fits=[]
    for c,eps in res[:8]:
        r=minimize(lambda p: cosmo.Model.chi2(J(p,eps)) if J(p,eps).ok else 1e10,p0,method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-3,'maxiter':150})
        fits.append(r.fun)
    raw=np.array([r[0] for r in res])
    out[s]=dict(raw_median=float(np.median(raw)),frac_raw_below_lcdm=float(np.mean(raw<1402.11)),best_refit=sorted(fits)[:3])
    print('jitter %.2f: median chi2 %.1f, %.1f%% of histories beat LCDM before refit, best refit %s'%(s,np.median(raw),100*np.mean(raw<1402.11),np.round(sorted(fits)[:3],1)),flush=True)
json.dump(out,open('jitter.json','w'),indent=1)
