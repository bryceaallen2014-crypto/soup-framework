"""Permeable horizon: dark energy y (units of critical density today) fed through the horizon.
dy/dt = 3H F ;  tau dF/dt = s(H) (y_out - y) - F ;  s = k (H0/H)^(2n)   (permeability grows with horizon area A ~ H^-2)
tau -> 0 gives first-order gap relaxation dy/dt = 3H s (y_out - y). Time in 1/H0."""
import numpy as np, cosmo, json, sys
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq, minimize
def sol(k,n,tau_gyr,yout,h,Om,Or):
    tau=tau_gyr*h/9.7779
    def rhs(x,Y):
        y,F=Y; a=np.exp(x); E=np.sqrt(Or/a**4+Om/a**3+max(y,0)+1e-300)
        s=k*E**(-2*n)
        if tau<=1e-6:
            return [3*s*(yout-y), 0.0]
        return [3*F, (s*(yout-y)-F)/(tau*E)]
    return solve_ivp(rhs,[np.log(1e-7),0.0],[0.0,0.0],method='LSODA',rtol=1e-8,atol=1e-12,dense_output=True)
class Mem(cosmo.Model):
    def __init__(self,p,mode):
        h,wb,wc=p[:3]
        if mode=='gap': k,n,tau=p[3],0.0,0.0
        elif mode=='gapn': k,n,tau=p[3],p[4],0.0
        else: k,n,tau=p[3],p[4],p[5]
        cosmo.Model.__init__(self,'lcdm',[h,wb,wc]); self.kind='mem'
        if k<=0 or tau<0 or n<-0.5 or n>3: self.ok=False; return
        try:
            yo=brentq(lambda Y: sol(k,n,tau,Y,h,self.Om,self.Or).sol(0.0)[0]-self.ODE,0.3*self.ODE,30*self.ODE,xtol=1e-7)
        except Exception: self.ok=False; return
        s=sol(k,n,tau,yo,h,self.Om,self.Or); self.s=s; self.yout=yo
        z=self.zg; a=1/(1+z)
        self.de=np.clip(s.sol(np.log(np.maximum(a,1e-7)))[0],0,None)
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic'); self.ok=True
def chi(p,mode):
    try:
        m=Mem(p,mode); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
if __name__=='__main__':
    mode=sys.argv[1]
    base=[0.6793,0.02234,0.1220]
    starts={'gap':[[1.0],[0.3],[3.0]],
            'gapn':[[1.0,0.5],[0.5,1.0],[2.0,1.5]],
            'mem':[[1.0,0.5,2.0],[0.5,1.0,4.0],[2.0,1.0,1.0],[1.0,1.5,3.0]]}[mode]
    best=None
    for s in starts:
        r=minimize(chi,base+s,args=(mode,),method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-2,'maxiter':1500})
        print(mode,'start',s,'->',round(r.fun,2),np.round(r.x,4),flush=True)
        if best is None or r.fun<best.fun: best=r
    m=Mem(best.x,mode)
    zz=np.array([0,0.3,0.5,1,1.5,2,3]); yz=m.s.sol(np.log(1/(1+zz)))[0]
    out=dict(mode=mode,x=list(best.x),chi2=best.fun,bao=m.chi2_bao(),cmb=m.chi2_cmb(),sn=m.chi2_sn(),yout_over_ODE=m.yout/m.ODE,
             de_over_today=list(yz/m.ODE))
    json.dump(out,open('mem_%s.json'%mode,'w'),indent=1)
    print('BEST',mode,json.dumps(out),flush=True)
