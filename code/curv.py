import numpy as np, cosmo, json, sys
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import minimize
class K(cosmo.Model):
    """Omega_k > 0 open, < 0 closed. Dark-energy shape of the flat model kept; amount reduced by Omega_k."""
    def __init__(self,kind,p,Ok):
        cosmo.Model.__init__(self,kind,p)
        if not self.ok: return
        fac=(self.ODE-Ok)/self.ODE
        if fac<=0: self.ok=False; return
        z=self.zg; self.de=self.de*fac; self.ODE=self.ODE-Ok; self.Ok=Ok
        E2=self.Or*(1+z)**4+self.Om*(1+z)**3+Ok*(1+z)**2+self.de
        if np.any(E2<=0): self.ok=False; return
        self.E=np.sqrt(E2); h=self.h; DH=cosmo.C/(100*h)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)
        if abs(Ok)<1e-8: DM=chi
        elif Ok>0: DM=np.sinh(np.sqrt(Ok)*chi)/np.sqrt(Ok)
        else: DM=np.sin(np.sqrt(-Ok)*chi)/np.sqrt(-Ok)
        self.chi=interp1d(z,DM*DH,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
def chi(q,kind,n):
    try:
        m=K(kind,list(q[:n]),q[n]); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
kind=sys.argv[1]
f=json.load(open('fits.json'))['bao+cmb+sn'][kind]['x']; n=len(f)
r=minimize(chi,list(f)+[0.0],args=(kind,n),method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-3,'maxiter':4000})
prof=[]
for Ok in [-0.01,-0.005,-0.002,0.0,0.002,0.005,0.01]:
    rr=minimize(lambda q: chi(list(q)+[Ok],kind,n),r.x[:n],method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-3,'maxiter':3000})
    prof.append((Ok,round(rr.fun,2)))
print(json.dumps(dict(kind=kind,flat_chi2=json.load(open('fits.json'))['bao+cmb+sn'][kind]['chi2'],best_Ok=r.x[n],chi2=r.fun,profile=prof)),flush=True)
