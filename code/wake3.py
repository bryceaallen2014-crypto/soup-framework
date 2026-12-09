import numpy as np
from scipy.special import j1
K=2*np.pi
def run(Me,C,gam=0.2,kap=0.0,N=3000,sub=10,seed=0):
    """continuous-time version: sub substeps per tick, ripple laid continuously, push/drag spread smoothly"""
    dt=1.0/sub; rng=np.random.default_rng(seed)
    L=int(6*Me*sub)+5; buf=np.zeros((L,2)); age=np.arange(L)*dt; w=np.exp(-age/Me)*dt
    x=np.zeros(2); v=rng.normal(0,1e-3,2); idx=0; filled=0; traj=np.zeros((N,2)); drag=-np.log(1-gam)
    for n in range(N*sub):
        if filled>sub//2:
            order=(idx-1-np.arange(filled))%L   # newest first
            d=x-buf[order]; r=np.hypot(d[:,0],d[:,1])+1e-12
            g=(-K*j1(K*r)/r)[:,None]*d
            F=-C*(w[:filled,None]*g).sum(0)
        else: F=0
        v=v+dt*(F-drag*v-kap*x); x=x+dt*v
        buf[idx]=x; idx=(idx+1)%L; filled=min(filled+1,L)
        if (n+1)%sub==0: traj[(n+1)//sub-1]=x
    return traj
if __name__=="__main__":
    import time
    for Me in [5,10,20,30]:
        for C in [0.003,0.005,0.008]:
            t0=time.time(); t=run(Me,C,N=800)
            print(Me,C,round(np.linalg.norm(np.diff(t[-200:],axis=0),axis=1).mean(),4),round(time.time()-t0,1),"s")
