import numpy as np, json
from scipy.integrate import solve_ivp
from bounce import k,hs,hn,Tmax,MP,f
def run(beta,d=1e-3,Nmax=150):
    def H(T): return np.sqrt(max(f(T),0.0))
    def rhs(N,y): T=y[0]; h=H(T); return [T*(-1+beta*h**3/(3*hn*T**3))]
    Ns=np.linspace(0,Nmax,30001); s=solve_ivp(rhs,[0,Nmax],[(1-d)*Tmax],t_eval=Ns,method='LSODA',rtol=1e-11,atol=1e-40)
    T=s.y[0]; Hs=np.array([H(t) for t in T]); eps=-np.gradient(np.log(np.maximum(Hs,1e-300)),s.t)
    acc=np.where(eps<1)[0]
    if len(acc)==0: return dict(efolds=0,Tend=None,Tmin=T.min()*MP)
    i0=acc[0]; after=np.where(eps[i0:]>=1)[0]
    if len(after)==0: return dict(efolds=np.inf,Tend=None,Tmin=T.min()*MP)
    ie=i0+after[0]; return dict(efolds=float(s.t[ie]-s.t[i0]),Tend=float(T[ie]*MP),Hend=float(Hs[ie]*MP))
if __name__=="__main__":
    for lb in np.linspace(-2,4,25):
        r=run(10**lb); print('log10 beta %+.2f'%lb,{a:('%.3g'%b if isinstance(b,float) else b) for a,b in r.items()})
