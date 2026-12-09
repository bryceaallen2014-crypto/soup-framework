"""Pipeline with stiffness tied to the horizon: kappa = kappa0 * (H/H0)^p. p=0: intrinsic stiffness; p>0: horizon-set."""
import numpy as np, cosmo, sys, json
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq, minimize
P=float(sys.argv[1])
def g_sol(tau_o,zeta,h,R,Om,Or):
    H0g=h/9.7779; tp=tau_o/(2*zeta)*H0g; ka=1/(2*zeta*tau_o)/H0g
    def rhs(x,y):
        t,g,ph=y; a=np.exp(x); E=np.sqrt(Or/a**4+Om/a**3+R*max(g,0)+1e-300)
        return [1/E,ph/E,(ka*E**P*(1-g)-ph)/(tp*E)]
    return solve_ivp(rhs,[np.log(1e-7),np.log(3.0)],[1e-14/(2*np.sqrt(Or)),0,0],method='LSODA',rtol=1e-8,atol=1e-12,dense_output=True)
class St(cosmo.Model):
    def __init__(self,p):
        h,ob,oc,tau,zeta=p; cosmo.Model.__init__(self,'lcdm',[h,ob,oc]); self.kind='st'
        if tau<=0 or zeta<=0: self.ok=False; return
        try: R=brentq(lambda R: R*g_sol(tau,zeta,h,R,self.Om,self.Or).sol(0.0)[1]-self.ODE,0.05*self.ODE,50*self.ODE,xtol=1e-7)
        except Exception: self.ok=False; return
        s=g_sol(tau,zeta,h,R,self.Om,self.Or); z=self.zg; a=1/(1+z)
        self.de=R*np.clip(s.sol(np.log(a))[1],0,None); self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic'); self.ok=True
def chi(p):
    try:
        m=St(p); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
best=None
for s in [[1.98,0.62],[1.0,0.5],[4.0,0.8],[0.5,0.4]]:
    r=minimize(chi,[0.6793,0.02234,0.1220]+s,method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':1500})
    if best is None or r.fun<best.fun: best=r
print(json.dumps(dict(p=P,chi2=best.fun,tau=best.x[3],zeta=best.x[4])),flush=True)
