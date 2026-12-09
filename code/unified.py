"""Unified model: one field psi (lightest-neutrino twist, units of reduced Planck mass) with potential
derived from m1 = 2a|cos(psi/2F)|, V ∝ m1^4  ->  U = A (1+cos(psi/F))^2 ; dark matter per-particle coupling rho_c ∝ e^{beta psi}."""
import numpy as np, cosmo, json, sys
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq, minimize
def U(ps,A,F,shape): c=1+np.cos(ps/F); return A*(c**2 if shape=='nu' else c)
def dU(ps,A,F,shape): s=-np.sin(ps/F)/F; c=1+np.cos(ps/F); return A*(2*c*s if shape=='nu' else s)
def sol(th,beta,F,A,Ob,Oce,Or,shape):
    def rhs(x,y):
        t,ps,pd=y; a=np.exp(x); rc=Oce/a**3*np.exp(beta*ps)
        E=np.sqrt(max(Or/a**4+Ob/a**3+rc+(0.5*pd**2+U(ps,A,F,shape))/3,1e-300))
        return [1/E,pd/E,(-3*E*pd-dU(ps,A,F,shape)-3*beta*rc)/E]
    return solve_ivp(rhs,[np.log(1e-6),0.0],[1e-12/(2*np.sqrt(Or)),th*F,0.0],method='LSODA',rtol=1e-9,atol=1e-12,dense_output=True)
class Uni(cosmo.Model):
    def __init__(self,p,shape='nu',F=1.0):
        h,ob,oc,th,beta=p[:5]
        if len(p)>5: F=p[5]
        self.kind='uni'; self.h,self.ob,self.oc=h,ob,oc; self.Om=(ob+oc+0.000645)/h**2; self.Or=cosmo.omega_r(h); self.ok=False
        if not (0<th<np.pi) or abs(beta)>1 or F<=0.05 or F>20: return
        Ob=(ob+0.000645)/h**2; Oce=oc/h**2
        def today(A):
            s=sol(th,beta,F,A,Ob,Oce,self.Or,shape); y=s.sol(0.0)
            return s,Oce*np.exp(beta*y[1]),(0.5*y[2]**2+U(y[1],A,F,shape))/3
        f=lambda A:(lambda r:self.Or+Ob+r[1]+r[2]-1)(today(A))
        grid=[0.01,0.1,0.3,1,3,10,30,100]; fv=[f(g) for g in grid]; A=None
        for i in range(len(grid)-1):
            if fv[i]<0<fv[i+1]:
                A=brentq(f,grid[i],grid[i+1],xtol=1e-10); break
        if A is None: return
        s,rc0,rde0=today(A); self.A,self.s,self.Oce,self.F,self.beta,self.shape=A,s,Oce,F,beta,shape
        self.Oc0=rc0; self.ODE=rde0; self.Ob_=Ob
        z=np.concatenate([np.linspace(0,3,600),np.geomspace(3.01,1200,600)]); a=1/(1+z); Y=s.sol(np.log(np.maximum(a,1e-6)))
        rc=Oce/a**3*np.exp(beta*Y[1]); rde=(0.5*Y[2]**2+U(Y[1],A,F,shape))/3
        self.zg=z; self.de=rde+rc-Oce/a**3; self.rde=rde
        self.E=np.sqrt(self.Or*(1+z)**4+Ob*(1+z)**3+rc+rde)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic'); self.ok=True
def chi(p,shape,F=1.0):
    try:
        m=Uni(p,shape,F); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
if __name__=='__main__':
    shape=sys.argv[1]; freeF=len(sys.argv)>2
    base=[0.6788,0.02236,0.1212]; best=None
    starts=[[0.5,0.0],[1.0,-0.02],[1.5,0.02],[2.2,0.0],[2.8,0.0]]
    for s in starts:
        p0=base+s+([1.0] if freeF else [])
        r=minimize(chi,p0,args=(shape,),method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-3,'maxiter':2000})
        print(shape,'F free' if freeF else 'F=1','start',s,'->',round(r.fun,2),np.round(r.x,4),flush=True)
        if best is None or r.fun<best.fun: best=r
    m=Uni(best.x,shape)
    zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
    out=dict(shape=shape,freeF=freeF,x=list(best.x),chi2=best.fun,A=m.A,Oc0=m.Oc0,Oce=m.Oce,peak=float(de[i]),zpeak=float(zz[i]),de_z2=float(np.interp(2,zz,de)),
             de_list=[float(np.interp(z,zz,de)) for z in [0,0.3,0.5,1,1.5,2,3]])
    json.dump(out,open('uni_%s%s.json'%(shape,'_F' if freeF else ''),'w'),indent=1); print('BEST',json.dumps(out),flush=True)
