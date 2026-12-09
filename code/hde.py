"""Holographic dark energy (Li 2004): rho_DE = 3 c^2 Mpl^2 / L^2, L = future event horizon.
dOmega/dlna = Omega[(1-Omega)(1+2 sqrt(Omega)/c) + Omega_r]."""
import numpy as np, cosmo, json
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import minimize
class HDE(cosmo.Model):
    def __init__(self,p):
        h,ob,oc,c=p; cosmo.Model.__init__(self,'lcdm',[h,ob,oc]); self.kind='hde'
        if not (0.2<c<5): self.ok=False; return
        Om,Or=self.Om,self.Or
        def rhs(x,y):
            O=min(max(y[0],1e-30),0.999999); a=np.exp(x)
            E2=(Om/a**3+Or/a**4)/(1-O); Orr=Or/a**4/E2
            return [O*((1-O)*(1+2*np.sqrt(O)/c)+Orr)]
        s=solve_ivp(rhs,[0.0,np.log(1/1201)],[self.ODE],method='LSODA',rtol=1e-10,atol=1e-14,dense_output=True)
        self.s=s; z=self.zg; a=1/(1+z); O=np.clip(s.sol(np.log(a))[0],0,0.999999)
        E2=(Om/a**3+Or/a**4)/(1-O); self.de=O*E2; self.E=np.sqrt(E2)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
    def ODE_early(self,a):
        a=max(a,1/1201); return float(np.interp(1/a-1,self.zg,self.de))
def chi(p):
    try:
        m=HDE(p); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
best=None
for c in [0.6,0.8,1.0,1.3]:
    r=minimize(chi,[0.68,0.0224,0.121,c],method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-3,'maxiter':2000})
    if best is None or r.fun<best.fun: best=r
m=HDE(best.x); zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]
O0=m.ODE; w0=-1/3-2*np.sqrt(O0)/(3*best.x[3])
prof=[]
for c in [0.5,0.7,1.0,1.5]:
    r=minimize(lambda q: chi(list(q)+[c]),best.x[:3],method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-3}); prof.append((c,round(r.fun,2)))
out=dict(chi2=best.fun,x=list(best.x),w0=w0,de=[round(float(np.interp(z,zz,de)),3) for z in [0,0.3,0.6,1,1.5,2,3]],profile=prof)
print(json.dumps(out)); json.dump(out,open('hde.json','w'))
