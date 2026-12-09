"""Dark energy tied to black-hole formation, which follows cosmic star formation (Madau & Dickinson 2014):
psi(z) ∝ (1+z)^2.7 / (1+((1+z)/2.9)^5.6).
'all'  : all dark energy from accumulated BHs that keep constant energy density once formed (k=3 coupling): rho ∝ ∫ psi dt / a^3
'cum'  : steady floor + fraction f from accumulated BHs
'rate' : steady floor * (1 + eps*(psi/psi0 - 1))"""
import numpy as np, cosmo, sys, json
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import minimize
MODE=sys.argv[1]
psi=lambda z: (1+z)**2.7/(1+((1+z)/2.9)**5.6)
class BH(cosmo.Model):
    def __init__(self,p):
        h,ob,oc=p[:3]; cosmo.Model.__init__(self,'lcdm',[h,ob,oc]); self.kind='bh'
        z=self.zg; zz=np.linspace(0,30,6000)
        Ef=np.sqrt(self.Or*(1+zz)**4+self.Om*(1+zz)**3+self.ODE)
        dtdz=1/((1+zz)*Ef)
        # cumulative from high z down to z: I(z) = ∫_z^30 psi(z') (1+z')^3 dt/dz' dz'
        g=psi(zz)*(1+zz)**3*dtdz
        I=np.concatenate([[0],cumulative_trapezoid(g[::-1],zz[::-1])])[::-1]*-1
        I=I-I[-1]; I=np.abs(I)
        Iz=np.interp(z,zz,I)
        if MODE=='all': shape=Iz/Iz[0]
        elif MODE=='cum':
            f=p[3]
            if not (0<=f<=1.5): self.ok=False; return
            shape=(1-f)+f*Iz/Iz[0]
        else:
            eps=p[3]; shape=1+eps*(psi(z)/psi(0)-1)
        self.de=self.ODE*shape
        if np.any(self.de<0): self.ok=False; return
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
def chi(p):
    try:
        m=BH(p); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
best=None
starts={'all':[[]],'cum':[[0.1],[0.5],[1.0]],'rate':[[0.02],[0.1],[-0.05]]}[MODE]
for s in starts:
    r=minimize(chi,[0.6793,0.02234,0.1220]+s,method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-3,'maxiter':3000})
    if best is None or r.fun<best.fun: best=r
m=BH(best.x); zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
print(json.dumps(dict(mode=MODE,chi2=best.fun,x=list(best.x),peak=float(de[i]),zpeak=float(zz[i]),de=[round(float(np.interp(z,zz,de)),3) for z in [0,0.3,0.6,1,1.5,2,3]])),flush=True)
