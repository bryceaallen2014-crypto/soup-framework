import numpy as np, cosmo, sys, json
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import minimize
from scipy.special import erfc
psi=lambda z: (1+z)**2.7/(1+((1+z)/2.9)**5.6)
class Comb(cosmo.Model):
    def __init__(self,p):
        h,ob,oc,f,eps,sig=p; cosmo.Model.__init__(self,'lcdm',[h,ob,oc]); self.kind='comb'
        if not (0<=f<=1.2) or not (0.2<sig<15): self.ok=False; return
        z=self.zg; zz=np.linspace(0,30,6000)
        Ef=np.sqrt(self.Or*(1+zz)**4+self.Om*(1+zz)**3+self.ODE)
        g=psi(zz)*(1+zz)**3/((1+zz)*Ef)
        I=-np.concatenate([[0],cumulative_trapezoid(g[::-1],zz[::-1])])[::-1]; I=np.abs(I-I[-1])
        Ibh=np.interp(z,zz,I)/I[0]
        xs=np.linspace(np.log(1e-4),0,3000); aa=np.exp(xs); D=cosmo.D_lcdm(aa,self.Om)
        fc=erfc(1.686/(np.sqrt(2)*sig*D)); E=np.sqrt(self.Or/aa**4+self.Om/aa**3+self.ODE)
        S=np.gradient(fc,xs)*E; Sz=np.interp(np.log(1/(1+z)),xs,S,left=S[0])
        self.de=self.ODE*((1-f)+f*Ibh+eps*(Sz-S[-1]))
        if np.any(self.de<0): self.ok=False; return
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
def chi(p):
    try:
        m=Comb(p); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
if __name__=='__main__':
    s=[float(v) for v in sys.argv[1:]]
    r=minimize(chi,[0.6768,0.02241,0.1211]+s,method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':3000})
    m=Comb(r.x); zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
    print(json.dumps(dict(start=s,chi2=r.fun,x=list(r.x),peak=float(de[i]),zpeak=float(zz[i]),de=[round(float(np.interp(z,zz,de)),3) for z in [0,0.3,0.6,1,1.5,2,3]])),flush=True)
    # profile over f
    if s==[0.3,1.0,1.2]:
        for f in [0.0,0.25,0.5,0.75,1.0]:
            rr=minimize(lambda q: chi([q[0],q[1],q[2],f,q[3],q[4]]),[r.x[0],r.x[1],r.x[2],r.x[4],r.x[5]],method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':2000})
            print(json.dumps(dict(profile_f=f,chi2=rr.fun,eps=rr.x[3],sig=rr.x[4])),flush=True)
