import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import zeta
k=8*np.pi; hs=np.pi**2/30*106.75; hn=3*zeta(3)/(4*np.pi**2)*90
Tmax=np.sqrt(32*hs/(k*hn**2)); MP=1.22e19
def f(T): return (k/3)*(hs*T**4-(k/32)*hn**2*T**6)
def run(beta,Tb_frac=0.9,Nmax=120):
    Tb=Tb_frac*Tmax; inva2=f(Tb)            # bounce: H=0 -> 1/a_b^2 = f(Tb), set a_b so N=0 there
    def H(N,T): return np.sqrt(max(f(T)-inva2*np.exp(-2*N),0.0))
    def rhs(N,y): T=y[0]; h=H(N,T); return [T*(-1+beta*h**3/(3*hn*T**3))]
    Ns=np.linspace(0,Nmax,24001); s=solve_ivp(rhs,[0,Nmax],[Tb],t_eval=Ns,method='LSODA',rtol=1e-10,atol=1e-30)
    T=s.y[0]; Hs=np.array([H(n,t) for n,t in zip(s.t,T)])
    eps=-np.gradient(np.log(np.maximum(Hs,1e-300)),s.t)
    acc=np.where(eps<1)[0]
    if len(acc)==0: return None
    i0=acc[0]; after=np.where(eps[i0:]>=1)[0]
    if len(after)==0: return dict(efolds=np.inf,Tend=None)
    ie=i0+after[0]; return dict(efolds=s.t[ie],Tend=T[ie]*MP,Tb=Tb*MP,Tmax=Tmax*MP)
if __name__=="__main__":
    print('T_max = %.3e GeV'%(Tmax*MP))
    for lb in np.linspace(0,8,17):
        r=run(10**lb); print('log10 beta %.1f'%lb, r if r is None else {k_:('%.3g'%v if v is not None else None) for k_,v in r.items()})
