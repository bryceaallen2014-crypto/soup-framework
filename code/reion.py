"""Dark energy response triggered by reionization: source S = ionized fraction x_e(z), Planck tanh form
(x_e = 0.5[1+tanh((y_re - y)/dy)], y=(1+z)^1.5, dy=1.5 sqrt(1+z_re) dz). Spring rate = H(z_re). Free: damping only."""
import numpy as np, cosmo, sys, json
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq, minimize
ZRE=float(sys.argv[1]); DZ=float(sys.argv[2]) if len(sys.argv)>2 else 0.5
def xe(z):
    y=(1+z)**1.5; yre=(1+ZRE)**1.5; dy=1.5*np.sqrt(1+ZRE)*DZ
    return 0.5*(1+np.tanh((yre-y)/dy))
def g_sol(zeta,R,Om,Or):
    w=np.sqrt(Or*(1+ZRE)**4+Om*(1+ZRE)**3)
    def rhs(x,y):
        g,ph=y; a=np.exp(x); E=np.sqrt(Or/a**4+Om/a**3+R*max(g,0)+1e-300)
        return [ph/E,(w**2*(xe(1/a-1)-g)-2*zeta*w*ph)/E]
    return solve_ivp(rhs,[np.log(1/60.),0.0],[0,0],method='LSODA',rtol=1e-8,atol=1e-12,dense_output=True,max_step=0.02)
class Re(cosmo.Model):
    def __init__(self,p):
        h,ob,oc,zeta=p; cosmo.Model.__init__(self,'lcdm',[h,ob,oc]); self.kind='re'
        if zeta<=0.02 or zeta>3: self.ok=False; return
        try: R=brentq(lambda R: R*g_sol(zeta,R,self.Om,self.Or).sol(0.0)[0]-self.ODE,0.05*self.ODE,50*self.ODE,xtol=1e-7)
        except Exception: self.ok=False; return
        s=g_sol(zeta,R,self.Om,self.Or); z=self.zg; a=1/(1+z)
        self.de=R*np.clip(np.where(z<59,s.sol(np.log(np.maximum(a,1/60.)))[0],0),0,None)
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
def chi(p):
    try:
        m=Re(p); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
best=None
for zt in [0.4,0.6,0.9]:
    r=minimize(chi,[0.6807,0.0223,0.1226,zt],method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':1500})
    if best is None or r.fun<best.fun: best=r
m=Re(best.x); zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
print(json.dumps(dict(z_re=ZRE,dz=DZ,chi2=best.fun,x=list(best.x),peak=float(de[i]),zpeak=float(zz[i]),de=[round(float(np.interp(z,zz,de)),3) for z in [0,0.3,0.6,1,1.5,2,3]])),flush=True)
