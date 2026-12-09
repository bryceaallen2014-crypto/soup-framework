import numpy as np
from scipy.special import j1
K=2*np.pi
def run(Me,C,kap,N,sigma=0.0,x0=(0,0),v0=(0,0),gam=0.2,sub=10,seed=0):
    """wake3 + background jiggle: random velocity kick sigma*sqrt(dt)*N(0,1) each substep; chosen start."""
    dt=1.0/sub; rng=np.random.default_rng(seed)
    L=int(6*Me*sub)+5; buf=np.zeros((L,2)); w=np.exp(-np.arange(L)*dt/Me)*dt
    x=np.array(x0,float); v=np.array(v0,float)+rng.normal(0,1e-3,2); idx=0; filled=0; traj=np.zeros((N,2)); drag=-np.log(1-gam)
    for n in range(N*sub):
        if filled>sub//2:
            order=(idx-1-np.arange(filled))%L; d=x-buf[order]; r=np.hypot(d[:,0],d[:,1])+1e-12
            F=-C*((w[:filled]*(-K*j1(K*r)/r))[:,None]*d).sum(0)
        else: F=0
        v=v+dt*(F-drag*v-kap*x)+sigma*np.sqrt(dt)*rng.normal(0,1,2); x=x+dt*v
        buf[idx]=x; idx=(idx+1)%L; filled=min(filled+1,L)
        if (n+1)%sub==0: traj[(n+1)//sub-1]=x
    return traj
