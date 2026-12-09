"""'Shadow' model: nothing enters; dark energy y is formed inside from dark matter (comoving DM density u loses a^3 dy).
Drive: inside clumpiness opens the exchange: dy/dt = 3H F, tau dF/dt = k D^m (y_out - y) - F."""
import numpy as np, cosmo, json, sys
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq, minimize
def Dtab(Om):
    xs=np.linspace(np.log(1e-7),0,400); D=cosmo.D_lcdm(np.exp(xs),Om); return xs,D
def sol(k,m,tau_gyr,yout,h,Ob,Oce,Or,xs,D):
    tau=tau_gyr*h/9.7779
    def rhs(x,Y):
        t,y,F,u=Y; a=np.exp(x)
        E=np.sqrt(max(Or/a**4+(Ob+u)/a**3+y,1e-300))
        s=k*np.interp(x,xs,D)**m
        dy=3*F/E*E  # dy/dt = 3 H F, with H=E  -> dy/dx = 3F
        dy=3*F
        return [1/E, dy, (s*(yout-y)-F)/(tau*E), -a**3*dy]
    return solve_ivp(rhs,[np.log(1e-7),0.0],[1e-14/(2*np.sqrt(Or)),0,0,Oce],method='LSODA',rtol=1e-7,atol=1e-12,dense_output=True)
class Shadow(cosmo.Model):
    def __init__(self,p):
        h,wb,wc,k,m,tau=p
        self.kind='shadow'; self.h,self.ob,self.oc=h,wb,wc
        self.Om=(wb+wc+0.000645)/h**2; self.Or=cosmo.omega_r(h); self.ok=False
        if k<=0 or tau<=0.05 or m<-1 or m>6: return
        Ob=(wb+0.000645)/h**2; Oce=wc/h**2; xs,D=Dtab(self.Om)
        f=lambda Y: (lambda v: self.Or+Ob+v[3]+v[1]-1)(sol(k,m,tau,Y,h,Ob,Oce,self.Or,xs,D).sol(0.0))
        try: yo=brentq(f,0.2,5.0,xtol=1e-7)
        except Exception: return
        s=sol(k,m,tau,yo,h,Ob,Oce,self.Or,xs,D); self.s=s; self.Ob_=Ob; self.Oce=Oce; self.yout=yo
        z=np.concatenate([np.linspace(0,3,600),np.geomspace(3.01,1200,600)]); a=1/(1+z); Y=s.sol(np.log(a))
        if np.any(Y[3]<0): return
        self.Oc0=Y[3][0]; self.ODE=Y[1][0]
        self.de=np.clip(Y[1],0,None)+(Y[3]-Oce)/a**3      # effective DE relative to standard DM scaling
        self.zg=z; self.E=np.sqrt(self.Or*(1+z)**4+(Ob+Y[3])*(1+z)**3+Y[1])
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic'); self.ok=True
    def ODE_early(self,a):
        Y=self.s.sol(np.log(max(a,1e-7))); return max(Y[1],0)+(Y[3]-self.Oce)/a**3
def chi(p):
    try:
        m=Shadow(p); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
if __name__=='__main__':
    base=[0.68,0.02233,0.1222]; best=None
    for s in [[3.76,1.40,1.95],[2.0,1.0,1.5],[5.0,2.0,2.5]]:
        r=minimize(chi,base+s,method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-2,'maxiter':1200})
        print('start',s,'->',round(r.fun,2),np.round(r.x,4),flush=True)
        if best is None or r.fun<best.fun: best=r
    m=Shadow(best.x)
    json.dump(dict(x=list(best.x),chi2=best.fun,bao=m.chi2_bao(),cmb=m.chi2_cmb(),sn=m.chi2_sn(),Oc0=m.Oc0,Oce=m.Oce,ODE=m.ODE,yout=m.yout),open('shadow.json','w'),indent=1)
    print('BEST',best.fun,list(best.x),'Oc0 %.4f Oce %.4f'%(m.Oc0,m.Oce),flush=True)
