import numpy as np
from scipy.special import j1
ALPHA=2*np.pi/0.14
def run(model,Me,C,kap,N=3000,sub=10,seed=0,gam=0.2,tau=None):
    """wake3 with per-ripple wavenumber: FIX k=2pi; DB k=ALPHA*|v| at deposit (de Broglie). Start at centre moving at 0.14."""
    dt=1.0/sub; rng=np.random.default_rng(seed); L=int(6*Me*sub)+5
    buf=np.zeros((L,2)); kb=np.zeros(L); w=np.exp(-np.arange(L)*dt/Me)*dt; drag=-np.log(1-gam)
    ub=0.14; tau=Me if tau is None else tau
    x=np.zeros(2); v=np.array([0.14,0.0])+rng.normal(0,1e-3,2); idx=0; filled=0; X=np.zeros((N,2)); U=np.zeros(N)
    for n in range(N*sub):
        if filled>sub//2:
            o=(idx-1-np.arange(filled))%L; d=x-buf[o]; r=np.hypot(d[:,0],d[:,1])+1e-12; k=kb[o]
            F=-C*((w[:filled]*(-k*j1(k*r)/r))[:,None]*d).sum(0)
        else: F=0
        v=v+dt*(F-drag*v-kap*x); x=x+dt*v
        buf[idx]=x; ub+=dt*(np.hypot(*v)-ub)/tau; kb[idx]=2*np.pi if model=="FIX" else ALPHA*ub; idx=(idx+1)%L; filled=min(filled+1,L)
        if (n+1)%sub==0: i=(n+1)//sub-1; X[i]=x; U[i]=np.hypot(*v)
    return X,U
