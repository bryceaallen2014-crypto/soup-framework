import numpy as np, cosmo, sys, json
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq, minimize
ZH=5.3; ZHE=float(sys.argv[1]); DZ=0.5
def tanhx(z,zr):
    y=(1+z)**1.5; yr=(1+zr)**1.5; dy=1.5*np.sqrt(1+zr)*DZ; return 0.5*(1+np.tanh((yr-y)/dy))
def g_sol(zeta,A,R,Om,Or):
    wH=np.sqrt(Or*(1+ZH)**4+Om*(1+ZH)**3); wE=np.sqrt(Or*(1+ZHE)**4+Om*(1+ZHE)**3)
    def rhs(x,y):
        g1,p1,g2,p2=y; a=np.exp(x); z=1/a-1
        g=(1-A)*g1+A*g2; E=np.sqrt(Or/a**4+Om/a**3+R*max(g,0)+1e-300)
        return [p1/E,(wH**2*(tanhx(z,ZH)-g1)-2*zeta*wH*p1)/E,p2/E,(wE**2*(tanhx(z,ZHE)-g2)-2*zeta*wE*p2)/E]
    return solve_ivp(rhs,[np.log(1/60.),0.0],[0,0,0,0],method='LSODA',rtol=1e-8,atol=1e-12,dense_output=True,max_step=0.02)
class Re2(cosmo.Model):
    def __init__(self,p):
        h,ob,oc,zeta,A=p; cosmo.Model.__init__(self,'lcdm',[h,ob,oc]); self.kind='re2'
        if zeta<=0.02 or zeta>3 or not (-0.5<=A<=1.0): self.ok=False; return
        G=lambda s,xx:(1-A)*s.sol(xx)[0]+A*s.sol(xx)[2]
        try: R=brentq(lambda R: R*G(g_sol(zeta,A,R,self.Om,self.Or),0.0)-self.ODE,0.05*self.ODE,50*self.ODE,xtol=1e-7)
        except Exception: self.ok=False; return
        s=g_sol(zeta,A,R,self.Om,self.Or); z=self.zg; a=1/(1+z)
        gg=np.where(z<59,G(s,np.log(np.maximum(a,1/60.))),0)
        self.de=R*np.clip(gg,0,None)
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
def chi(p):
    try:
        m=Re2(p); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
if __name__=='__main__':
    best=None
    for A0 in [0.0,0.1,0.25,0.5]:
        r=minimize(chi,[0.6809,0.02230,0.1226,0.62,A0],method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':1500})
        if best is None or r.fun<best.fun: best=r
    prof=[]
    for A in [0.0,0.07,0.15,0.24,0.4]:
        rr=minimize(lambda q: chi([q[0],q[1],q[2],q[3],A]),best.x[:4],method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':1000}); prof.append((A,round(rr.fun,2)))
    m=Re2(best.x); zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
    print(json.dumps(dict(z_He=ZHE,chi2=best.fun,x=list(best.x),A=best.x[4],profile=prof,peak=float(de[i]),zpeak=float(zz[i]),de=[round(float(np.interp(z,zz,de)),3) for z in [0,0.3,0.6,1,1.5,2,3]])),flush=True)
