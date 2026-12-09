import numpy as np, cosmo, sys, json
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq, minimize
from scipy.special import erfc
def g_sol(sig,zeta,R,Om,Or):
    xs=np.linspace(np.log(1/200.),0,3000); a=np.exp(xs); D=cosmo.D_lcdm(a,Om)
    S=erfc(1.686/(np.sqrt(2)*sig*D))
    if S[-1]<0.5: return None
    xh=np.interp(0.5,S,xs); ah=np.exp(xh); w=np.sqrt(Or/ah**4+Om/ah**3)
    def rhs(x,y):
        g,ph=y; aa=np.exp(x); E=np.sqrt(Or/aa**4+Om/aa**3+R*max(g,0)+1e-300)
        return [ph/E,(w**2*(np.interp(x,xs,S)-g)-2*zeta*w*ph)/E]
    return solve_ivp(rhs,[xs[0],0.0],[0,0],method='LSODA',rtol=1e-8,atol=1e-12,dense_output=True,max_step=0.02),1/ah-1
class KT(cosmo.Model):
    def __init__(self,p):
        h,ob,oc,sig,zeta=p; cosmo.Model.__init__(self,'lcdm',[h,ob,oc]); self.kind='kt'
        if not (1.0<sig<40) or zeta<=0.02 or zeta>3: self.ok=False; return
        f=lambda R:(lambda r: R*r[0].sol(0.0)[0]-self.ODE)(g_sol(sig,zeta,R,self.Om,self.Or))
        try: R=brentq(f,0.05*self.ODE,50*self.ODE,xtol=1e-7)
        except Exception: self.ok=False; return
        s,zh=g_sol(sig,zeta,R,self.Om,self.Or); self.zh=zh
        z=self.zg; a=1/(1+z); self.de=R*np.clip(np.where(z<199,s.sol(np.log(np.maximum(a,1/200.)))[0],0),0,None)
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
def chi(p):
    try:
        m=KT(p); return m.chi2() if m.ok else 1e10
    except Exception: return 1e10
# sigma(M) at z=0 from Eisenstein-Hu no-wiggle spectrum, normalized to sigma8=0.811
def sigmaM_table(h=0.68,Om=0.31,ob=0.0224,ns=0.965,s8=0.811):
    k=np.logspace(-4,3,4000)  # h/Mpc
    om=Om*h**2; fb=ob/om; theta=2.7255/2.7
    s=44.5*np.log(9.83/om)/np.sqrt(1+10*ob**0.75)
    ag=1-0.328*np.log(431*om)*fb+0.38*np.log(22.3*om)*fb**2
    q=lambda kk: kk*h*theta**2/om
    G=Om*h*(ag+(1-ag)/(1+(0.43*k*h*s)**4))
    qq=k*theta**2/G
    L=np.log(2*np.e+1.8*qq); Cq=14.2+731/(1+62.5*qq); T=L/(L+Cq*qq**2)
    P=k**ns*T**2
    def sig(R):
        x=k*R; W=3*(np.sin(x)-x*np.cos(x))/x**3
        return np.sqrt(np.trapezoid(P*W**2*k**2,k)/(2*np.pi**2))
    norm=s8/sig(8.0)
    rho=2.775e11*Om  # h^2 Msun/Mpc^3 -> M in Msun/h
    Ms=np.logspace(4,16,121); Rs=(3*Ms/(4*np.pi*rho))**(1/3)
    return Ms,np.array([sig(R) for R in Rs])*norm
if __name__=='__main__':
    st=[float(v) for v in sys.argv[1:3]]
    r=minimize(chi,[0.6809,0.02230,0.1226]+st,method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':1500})
    m=KT(r.x); Ms,sg=sigmaM_table()
    Mfit=float(np.exp(np.interp(-r.x[3],-sg,np.log(Ms))))
    zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
    print(json.dumps(dict(start=st,chi2=r.fun,x=list(r.x),sigma_M=r.x[3],mass_Msun_over_h=Mfit,z_half=m.zh,peak=float(de[i]),zpeak=float(zz[i]),de=[round(float(np.interp(z,zz,de)),3) for z in [0,0.3,0.6,1,1.5,2,3]])),flush=True)
