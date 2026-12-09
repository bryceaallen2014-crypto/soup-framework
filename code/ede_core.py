import numpy as np, json, cosmo
from scipy.integrate import cumulative_trapezoid, quad
from scipy.interpolate import interp1d
from scipy.optimize import minimize
WN=0.5
def rho_ede_shape(a,ac): return 2/((a/ac)**(3*(1+WN))+1)   # =1 at a=ac, flat before, a^-4.5 after
class EDE(cosmo.Model):
    def __init__(self,p,late='lcdm'):
        h,wb,wc,f,lzc=p[:5]
        if not (0<=f<0.3 and 2<lzc<5.5): self.ok=False; return
        if late=='lcdm': cosmo.Model.__init__(self,'lcdm',[h,wb,wc])
        else: cosmo.Model.__init__(self,'pipe',[h,wb,wc,p[5],p[6]])
        if not self.ok: return
        ac=1/(1+10**lzc); self.ac=ac
        bg=lambda a: self.Or/a**4+self.Om/a**3+self.ODE
        self.A=f/(1-f)*bg(ac)             # f = rho_ede/rho_tot at ac
        self.ODE_late=self.de.copy()
        z=self.zg; a=1/(1+z)
        self.de=self.de+self.A*rho_ede_shape(a,ac)
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
        self._late=late
        self._rdfac=self._rs(1060.,True)/self._rs(1060.,False)
    def ODE_early(self,a):
        base=float(np.interp(1/a-1,self.zg,self.ODE_late))
        return base+self.A*rho_ede_shape(a,self.ac)
    def _rs(self,zs,withE):
        og=2.469e-5; ob=self.ob; H0=100*self.h
        g=lambda a: self.Or/a**4+self.Om/a**3+(self.A*rho_ede_shape(a,self.ac) if withE else 0)
        f=lambda a: 1/(a**2*H0*np.sqrt(g(a))*np.sqrt(3*(1+3*ob/(4*og)*a)))
        return cosmo.C*quad(f,1e-8,1/(1+zs),limit=300,points=[self.ac])[0]
    def rd(self): return cosmo.Model.rd(self)*self._rdfac
def chi(p,late):
    try:
        m=EDE(p,late); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
