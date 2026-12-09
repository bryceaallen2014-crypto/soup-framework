"""Everpresent Lambda Model 2 (Zwane, Afshordi, Sorkin 2017): Omega_de(lna)=tanh(G(lna)), G Gaussian process,
<G G'> = alpha^2 exp(-mu (dlna)^2/2). H^2 = rho_m+rho_r over (1-Omega_de)."""
import numpy as np, cosmo
from scipy.integrate import cumulative_trapezoid, quad
from scipy.interpolate import interp1d
X=np.linspace(np.log(1e-8),0,700)
def chol(alpha,mu):
    D=X[:,None]-X[None,:]; K=alpha**2*np.exp(-mu*D**2/2)+1e-8*np.eye(len(X))
    return np.linalg.cholesky(K)
WR=2.469e-5*(1+0.2271*cosmo.NEFF)
def rs_int(wb,wm,Ode_fun,zs):
    og=2.469e-5
    f=lambda a: 1/(a**2*100*np.sqrt((WR/a**4+wm/a**3)/(1-Ode_fun(a)))*np.sqrt(3*(1+3*wb/(4*og)*a)))
    return cosmo.C*quad(f,1e-8,1/(1+zs),limit=300)[0]
class EP2(cosmo.Model):
    def __init__(self,G,wb,wc):
        self.kind='ever2'; self.ok=False
        Od=np.tanh(G); wm=wb+wc+0.000645
        h=np.sqrt((WR+wm)/(1-Od[-1]))
        if not (0.5<h<0.9): return
        self.h,self.ob,self.oc=h,wb,wc; self.Om=wm/h**2; self.Or=cosmo.omega_r(h); self.ODE=Od[-1]
        self._Od=interp1d(X,Od,bounds_error=False,fill_value=(Od[0],Od[-1]))
        z=np.concatenate([np.linspace(0,3,600),np.geomspace(3.01,1200,600)])
        a=1/(1+z); Oz=self._Od(np.log(a))
        E2=(self.Or/a**4+self.Om/a**3)/(1-Oz)
        self.de=E2-self.Or/a**4-self.Om/a**3; self.zg=z; self.E=np.sqrt(E2)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
        # drag-epoch sound horizon: rescale the fitting formula by the effect of early dark energy
        zd=1060.
        r=rs_int(wb,wm,lambda a: float(self._Od(np.log(a))),zd)/rs_int(wb,wm,lambda a:0.0,zd)
        self._rdfac=r; self.ok=True; self.Od_hist=Od
    def rd(self): return cosmo.Model.rd(self)*self._rdfac
    def ODE_early(self,a):  # in E^2 units relative to h
        O=float(self._Od(np.log(a))); base=self.Or/a**4+self.Om/a**3
        return base*O/(1-O)
