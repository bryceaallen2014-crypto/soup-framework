"""Universe adjusts instantly: dark energy tracks the current rate of transformation (structure formation).
rho_DE(a) = ODE*(1 + eps*(S(a)-S(1))). S: 'lna' = dfcoll/dln a, 'time' = dfcoll/dt (per Hubble time today), 'state' = fcoll."""
import numpy as np, cosmo, sys, json
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import minimize
from scipy.special import erfc
MODE=sys.argv[1]
class Inst(cosmo.Model):
    def __init__(self,p):
        h,ob,oc,eps,sig=p; cosmo.Model.__init__(self,'lcdm',[h,ob,oc]); self.kind='inst'
        if sig<=0.2 or sig>15: self.ok=False; return
        z=self.zg; a=1/(1+z)
        xs=np.linspace(np.log(1e-4),0,3000); aa=np.exp(xs); D=cosmo.D_lcdm(aa,self.Om)
        fc=erfc(1.686/(np.sqrt(2)*sig*D)); dfx=np.gradient(fc,xs)
        if MODE=='state': S=fc
        elif MODE=='lna': S=dfx
        else:
            E=np.sqrt(self.Or/aa**4+self.Om/aa**3+self.ODE); S=dfx*E      # per unit time (H0 units)
        Sz=np.interp(np.log(a),xs,S,left=S[0])
        self.de=self.ODE*(1+eps*(Sz-S[-1]))
        if np.any(self.de<0): self.ok=False; return
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
    def ODE_early(self,a): return float(np.interp(1/a-1,self.zg,self.de))
def chi(p):
    try:
        m=Inst(p); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
best=None
for s in [[0.2,1.0],[0.5,2.0],[-0.2,1.5],[1.0,3.0],[0.3,0.6],[2.0,1.2]]:
    r=minimize(chi,[0.6793,0.02234,0.1220]+s,method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':1500})
    if best is None or r.fun<best.fun: best=r
m=Inst(best.x); zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
print(json.dumps(dict(mode=MODE,chi2=best.fun,x=list(best.x),peak=float(de[i]),zpeak=float(zz[i]),de_z2=float(np.interp(2,zz,de)),
     de_list=[round(float(np.interp(z,zz,de)),3) for z in [0,0.3,0.6,1,1.5,2,3]])),flush=True)
