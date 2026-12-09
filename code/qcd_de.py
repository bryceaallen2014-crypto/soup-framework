import numpy as np, json, cosmo
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import minimize
class QH(cosmo.Model):
    """rho_DE = A*H + B*H^2 (in units of critical density today); B=0: pure QCD-ghost form rho ~ H Lambda_QCD^3."""
    def __init__(self,p,withB):
        h,wb,wc=p[:3]; B=p[3] if withB else 0.0
        self.kind='qh'; self.h,self.ob,self.oc=h,wb,wc
        self.Om=(wb+wc+0.000645)/h**2; self.Or=cosmo.omega_r(h); self.ok=True
        A=1-self.Om-self.Or-B
        if B>=1 or A<0: self.ok=False; return
        z=np.concatenate([np.linspace(0,3,600),np.geomspace(3.01,1200,600)])
        M=self.Or*(1+z)**4+self.Om*(1+z)**3
        # E^2 = M + A E + B E^2  ->  (1-B)E^2 - A E - M = 0
        E=(A+np.sqrt(A**2+4*(1-B)*M))/(2*(1-B))
        self.zg=z; self.E=E; self.de=A*E+B*E**2; self.ODE=A+B; self.A,self.B=A,B
        chi=cumulative_trapezoid(1/E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,E,kind='cubic')
    def ODE_early(self,a):
        M=self.Or/a**4+self.Om/a**3; E=(self.A+np.sqrt(self.A**2+4*(1-self.B)*M))/(2*(1-self.B))
        return self.A*E+self.B*E**2
def f(p,withB):
    try:
        m=QH(p,withB); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
out={}
for withB,p0 in [(False,[0.66,0.0224,0.121]),(True,[0.67,0.0224,0.121,0.3])]:
    best=None
    for start in [p0,[x*1.01 for x in p0],[x*0.99 for x in p0]]:
        r=minimize(f,start,args=(withB,),method='Nelder-Mead',options={'xatol':1e-7,'fatol':1e-4,'maxiter':4000})
        if best is None or r.fun<best.fun: best=r
    m=QH(best.x,withB)
    z=np.array([0,0.5,1]); 
    # effective w today: 1+w = -dln rho/(3 dln a)
    a=np.linspace(0.98,1.0,3); zz=1/a-1
    rho=[QH(best.x,withB).A*np.interp(x,m.zg,m.E)+m.B*np.interp(x,m.zg,m.E)**2 for x in zz]
    w0=-1-np.gradient(np.log(rho),np.log(a))[-1]/3
    out['ghost_H' if not withB else 'ghost_H_plus_H2']=dict(x=list(best.x),chi2=best.fun,bao=m.chi2_bao(),cmb=m.chi2_cmb(),sn=m.chi2_sn(),Om=m.Om,A=m.A,B=m.B,w0=w0)
    print('B free' if withB else 'pure H', 'chi2 %.1f  (bao %.1f cmb %.1f sn %.1f) h %.3f Om %.3f A %.3f B %.3f w0 %.3f'%(best.fun,m.chi2_bao(),m.chi2_cmb(),m.chi2_sn(),best.x[0],m.Om,m.A,m.B,w0))
json.dump(out,open('qcd_de.json','w'),indent=1)
