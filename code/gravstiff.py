"""Stiffness from gravitational equilibrium of the knots (virialized structures):
g'' + 2 zeta w g' + w^2 (g - 1) = 0  (time in 1/H0),  w^2 = fcoll(t) * 1.5*Om*(1+z)^3 * DELTA,
fcoll = erfc(1.686 / (sqrt2 sigM D)) (Press-Schechter collapsed fraction above a mass with z=0 rms sigM)."""
import numpy as np, cosmo, sys, json
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq, minimize
from scipy.special import erfc
DELTA=200.0
def g_sol(zeta,sigM,R,Om,Or):
    xs=np.linspace(np.log(1e-7),0.0,400); D=cosmo.D_lcdm(np.exp(xs),Om)
    def rhs(x,y):
        t,g,ph=y; a=np.exp(x); E=np.sqrt(Or/a**4+Om/a**3+R*max(g,0)+1e-300)
        Dx=np.interp(x,xs,D); fc=erfc(1.686/(np.sqrt(2)*sigM*max(Dx,1e-12)))
        w2=fc*1.5*Om/a**3*DELTA; w=np.sqrt(w2)
        return [1/E,ph/E,(w2*(1-g)-2*zeta*w*ph)/E]
    return solve_ivp(rhs,[np.log(1e-7),0.0],[1e-14/(2*np.sqrt(Or)),0,0],method='LSODA',rtol=1e-8,atol=1e-12,dense_output=True)
class GS(cosmo.Model):
    def __init__(self,p):
        h,ob,oc,zeta,sigM=p; cosmo.Model.__init__(self,'lcdm',[h,ob,oc]); self.kind='gs'
        if zeta<=0 or sigM<=0.1 or sigM>20: self.ok=False; return
        try: R=brentq(lambda R: R*g_sol(zeta,sigM,R,self.Om,self.Or).sol(0.0)[1]-self.ODE,0.05*self.ODE,50*self.ODE,xtol=1e-7)
        except Exception: self.ok=False; return
        s=g_sol(zeta,sigM,R,self.Om,self.Or); self.s=s; self.R=R
        z=self.zg; a=1/(1+z); self.de=R*np.clip(s.sol(np.log(a))[1],0,None)
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic'); self.ok=True
def chi(p):
    try:
        m=GS(p); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
if __name__=='__main__':
    st=[float(v) for v in sys.argv[1:3]]
    r=minimize(chi,[0.6793,0.02234,0.1220]+st,method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':1500})
    m=GS(r.x); Om=m.Om; D0=1.0
    fc0=erfc(1.686/(np.sqrt(2)*r.x[4])); w0=np.sqrt(fc0*1.5*Om*DELTA)
    zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
    print(json.dumps(dict(start=st,chi2=r.fun,x=list(r.x),fcoll_today=float(fc0),resp_time_today_gyr=float(9.7779/r.x[0]/w0),
        peak=float(de[i]),zpeak=float(zz[i]),de_z2=float(np.interp(2,zz,de)))),flush=True)
