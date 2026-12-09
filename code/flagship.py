"""FLAGSHIP: light floor reached through a gravitational-knotting-triggered response, with energy traded with dark matter.
S(a) = fraction of matter bound in clumps (Press-Schechter, scale sigma_M); spring rate w = H when S = 1/2; damping zeta.
dark energy y = R g ;  g'' + 2 zeta w g' + w^2 (g - S) = 0 (in time) ;  comoving dark matter u: du = -a^3 dy (per-particle exchange)."""
import numpy as np, cosmo, sys, json
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq, minimize
from scipy.special import erfc
XS=np.linspace(np.log(1/200.),0,3000)
def sol(sig,zeta,R,Ob,Oce,Or,Om):
    a=np.exp(XS); D=cosmo.D_lcdm(a,Om); S=erfc(1.686/(np.sqrt(2)*sig*D))
    if S[-1]<0.5: return None
    xh=np.interp(0.5,S,XS); ah=np.exp(xh); w=np.sqrt(Or/ah**4+Om/ah**3)
    def rhs(x,y):
        g,ph,u=y; aa=np.exp(x); E=np.sqrt(max(Or/aa**4+(Ob+u)/aa**3+R*max(g,0),1e-300))
        dg=ph/E
        return [dg,(w**2*(np.interp(x,XS,S)-g)-2*zeta*w*ph)/E,-aa**3*R*dg]
    return solve_ivp(rhs,[XS[0],0.0],[0,0,Oce],method='LSODA',rtol=1e-7,atol=1e-11,dense_output=True,max_step=0.04),1/ah-1
class Flag(cosmo.Model):
    def __init__(self,p):
        h,ob,oc,sig,zeta=p; self.kind='flag'; self.h,self.ob,self.oc=h,ob,oc
        self.Om=(ob+oc+0.000645)/h**2; self.Or=cosmo.omega_r(h); self.ok=False
        if not (2.0<sig<40) or zeta<=0.02 or zeta>3: return
        Ob=(ob+0.000645)/h**2; Oce=oc/h**2; self.Ob_=Ob; self.Oce=Oce
        def f(R):
            r=sol(sig,zeta,R,Ob,Oce,self.Or,self.Om)
            if r is None: raise ValueError
            v=r[0].sol(0.0); return self.Or+Ob+v[2]+R*v[0]-1
        try: R=brentq(f,0.3,3.0,xtol=1e-7)
        except Exception: return
        s,zh=sol(sig,zeta,R,Ob,Oce,self.Or,self.Om); self.s,self.R,self.zh=s,R,zh
        z=np.concatenate([np.linspace(0,3,600),np.geomspace(3.01,1200,600)]); a=1/(1+z)
        Y=s.sol(np.log(np.maximum(a,1/200.))); g=np.where(z<199,Y[0],0); u=np.where(z<199,Y[2],Oce)
        if np.any(u<0): return
        self.Oc0=u[0]; self.ODE=R*g[0]; self.zg=z
        self.de=R*np.clip(g,0,None)+(u-Oce)/a**3
        self.E=np.sqrt(self.Or*(1+z)**4+(Ob+u)*(1+z)**3+R*np.clip(g,0,None))
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic'); self.ok=True
    def ODE_early(self,a):
        return float(np.interp(1/a-1,self.zg,self.de))
def chi(p):
    try:
        m=Flag(p); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
def summary(m,x):
    zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
    # floor -> lightest neutrino mass (section 42 relation)
    rhoc=8.0992e-11*m.h**2; rfl=m.R*rhoc; v=246e9
    V=lambda mm,M: -(1/(32*np.pi**2))*mm**4*(np.log(mm**2/M**2)-1.5)
    m1=brentq(lambda mm: V(mm,v**2/mm)-rfl,1e-5,1e-1)
    d21,d31=7.49e-5,2.513e-3; msum=m1+np.sqrt(m1**2+d21)+np.sqrt(m1**2+d31)
    return dict(x=list(x),z_half=m.zh,peak=float(de[i]),zpeak=float(zz[i]),final_floor_over_today=float(m.R/m.ODE),
        Oc_early=m.Oce,Oc_today=m.Oc0,dm_change_pct=float(100*(m.Oc0/m.Oce-1)),m1_meV=m1*1e3,msum_meV=msum*1e3,
        de=[round(float(np.interp(z,zz,de)),3) for z in [0,0.3,0.6,1,1.5,2,3]],chi2_parts=dict(bao=m.chi2_bao(),cmb=m.chi2_cmb(),sn=m.chi2_sn()))
if __name__=='__main__':
    cat=sys.argv[1]
    if cat!='pantheon': cosmo.set_sn(cat)
    best=None
    for st in [[11.9,0.44],[9.0,0.6],[15.0,0.35]]:
        r=minimize(chi,[0.6816,0.02229,0.1228]+st,method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':1500})
        print(cat,'start',st,'->',round(r.fun,3),np.round(r.x,4),flush=True)
        if best is None or r.fun<best.fun: best=r
    out=dict(cat=cat,chi2=best.fun); out.update(summary(Flag(best.x),best.x))
    json.dump(out,open('flag_%s.json'%cat,'w'),indent=1); print('BEST',json.dumps(out),flush=True)
