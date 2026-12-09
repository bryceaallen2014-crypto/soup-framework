"""Tipping point: the confined phase opens at time t_c; dark energy responds as a damped spring whose
natural rate equals the expansion rate at that moment (w = H(t_c), not free).  Free: t_c (Gyr), zeta."""
import numpy as np, cosmo, sys, json
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq, minimize
def g_sol(tc_gyr,zeta,h,R,Om,Or,wfac=1.0):
    tc=tc_gyr*h/9.7779; wd=0.05*tc
    # expansion rate at t_c from matter+radiation only (dark energy negligible before onset)
    xs=np.linspace(np.log(1e-7),0,4000); a=np.exp(xs); E0=np.sqrt(Or/a**4+Om/a**3)
    t=cumulative_trapezoid(1/E0,xs,initial=0)+a[0]**2/(2*np.sqrt(Or))
    ac=np.exp(np.interp(tc,t,xs)); w=wfac*np.sqrt(Or/ac**4+Om/ac**3)
    def rhs(x,y):
        tt,g,ph=y; aa=np.exp(x); E=np.sqrt(Or/aa**4+Om/aa**3+R*max(g,0)+1e-300)
        S=1/(1+np.exp(-np.clip((tt-tc)/wd,-50,50)))
        return [1/E,ph/E,(w**2*(S-g)-2*zeta*w*ph)/E]
    return solve_ivp(rhs,[np.log(1e-7),0.0],[1e-14/(2*np.sqrt(Or)),0,0],method='LSODA',rtol=1e-8,atol=1e-12,dense_output=True,max_step=0.05),ac,w
class Tip(cosmo.Model):
    def __init__(self,p,wfac=1.0):
        h,ob,oc,tc,zeta=p; cosmo.Model.__init__(self,'lcdm',[h,ob,oc]); self.kind='tip'
        if not (0.05<tc<10) or zeta<=0.02 or zeta>3: self.ok=False; return
        try: R=brentq(lambda R: R*g_sol(tc,zeta,h,R,self.Om,self.Or,wfac)[0].sol(0.0)[1]-self.ODE,0.05*self.ODE,50*self.ODE,xtol=1e-7)
        except Exception: self.ok=False; return
        s,ac,w=g_sol(tc,zeta,h,R,self.Om,self.Or,wfac); self.ac,self.w,self.R=ac,w,R
        z=self.zg; a=1/(1+z); self.de=R*np.clip(s.sol(np.log(a))[1],0,None)
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
def chi(p,wfac=1.0):
    try:
        m=Tip(p,wfac); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
if __name__=='__main__':
    st=[float(v) for v in sys.argv[1:3]]
    r=minimize(chi,[0.6793,0.02234,0.1220]+st,method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':1500})
    m=Tip(r.x); h=r.x[0]; zc=1/m.ac-1
    zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
    print(json.dumps(dict(start=st,chi2=r.fun,x=list(r.x),t_c_gyr=r.x[3],z_c=zc,resp_time_gyr=9.7779/h/m.w,
        rho_m_over_final_DE_at_tc=m.Om/m.ac**3/m.R,peak=float(de[i]),zpeak=float(zz[i]),de=[round(float(np.interp(z,zz,de)),3) for z in [0,0.3,0.6,1,1.5,2,3]])),flush=True)
