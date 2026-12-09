"""Membrane variants. State: y (DE), F (flow), g1..g3 (graded skin stages).
drive P = s (y_out - y); graded skin: g_i relax in sequence with time tau_g/3 each; flow: tau dF/dt = g3 - F; dy/dt = 3 H F.
s = k * (H0/H)^(2n) [area]  or  k * (D/D0)^m [inside clumpiness]."""
import numpy as np, cosmo, json, sys
from scipy.integrate import solve_ivp, cumulative_trapezoid, quad
from scipy.interpolate import interp1d
from scipy.optimize import brentq, minimize
def growth_table(Om):
    xs=np.linspace(np.log(1e-7),0,400); D=cosmo.D_lcdm(np.exp(xs),Om)
    return interp1d(xs,D,bounds_error=False,fill_value=(D[0],1.0))
def sol(drv,k,expo,tau_gyr,taug_gyr,yout,h,Om,Or,Dt):
    tau=tau_gyr*h/9.7779; tg=max(taug_gyr,0)*h/9.7779/3
    def s_of(x,E): return k*(E**(-2*expo) if drv=='area' else Dt(x)**expo)
    def rhs(x,Y):
        y,F,g1,g2,g3=Y; a=np.exp(x); E=np.sqrt(Or/a**4+Om/a**3+max(y,0)+1e-300)
        P=s_of(x,E)*(yout-y)
        if tg>1e-6:
            d1=(P-g1)/(tg*E); d2=(g1-g2)/(tg*E); d3=(g2-g3)/(tg*E); src=g3
        else:
            d1=d2=d3=0.0; src=P
        if tau<=1e-6: return [3*src,0,d1,d2,d3]
        return [3*F,(src-F)/(tau*E),d1,d2,d3]
    return solve_ivp(rhs,[np.log(1e-7),0.0],[0,0,0,0,0],method='LSODA',rtol=1e-8,atol=1e-12,dense_output=True)
class Mem2(cosmo.Model):
    def __init__(self,p,mode):
        h,wb,wc=p[:3]; drv='area' if mode.startswith('area') else 'struct'
        k,expo,tau=p[3:6]; taug=p[6] if mode.endswith('graded') else 0.0
        cosmo.Model.__init__(self,'lcdm',[h,wb,wc]); self.kind='mem2'
        if k<=0 or tau<0 or taug<0 or expo<-1 or expo>6: self.ok=False; return
        Dt=growth_table(self.Om) if drv=='struct' else None
        f=lambda Y: sol(drv,k,expo,tau,taug,Y,h,self.Om,self.Or,Dt).sol(0.0)[0]-self.ODE
        try: yo=brentq(f,0.3*self.ODE,30*self.ODE,xtol=1e-7)
        except Exception: self.ok=False; return
        s=sol(drv,k,expo,tau,taug,yo,h,self.Om,self.Or,Dt); self.s=s; self.yout=yo
        z=self.zg; a=1/(1+z)
        self.de=np.clip(s.sol(np.log(np.maximum(a,1e-7)))[0],0,None)
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic'); self.ok=True
def chi(p,mode):
    try:
        m=Mem2(p,mode); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
if __name__=='__main__':
    mode=sys.argv[1]; base=[0.6799,0.02233,0.1222]
    starts={'struct':[[3.0,1.0,1.9],[1.0,2.0,2.5],[5.0,3.0,1.5]],
            'area_graded':[[3.2,0.48,1.9,0.5],[3.2,0.48,1.0,1.5],[2.0,0.8,1.5,3.0]],
            'struct_graded':[[3.0,1.0,1.9,0.5],[2.0,2.0,1.0,1.5],[5.0,3.0,1.5,3.0]]}[mode]
    best=None
    for s in starts:
        r=minimize(chi,base+s,args=(mode,),method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-2,'maxiter':1200})
        print(mode,'start',s,'->',round(r.fun,2),np.round(r.x,4),flush=True)
        if best is None or r.fun<best.fun: best=r
    m=Mem2(best.x,mode); zz=np.linspace(0,3,301); yz=m.s.sol(np.log(1/(1+zz)))[0]/m.ODE
    i=np.argmax(yz)
    out=dict(mode=mode,x=list(best.x),chi2=best.fun,peak=float(yz[i]),zpeak=float(zz[i]),
             de=[float(np.interp(z,zz,yz)) for z in [0,0.3,0.5,1,1.5,2,3]])
    json.dump(out,open('mem2_%s.json'%mode,'w'),indent=1); print('BEST',json.dumps(out),flush=True)
