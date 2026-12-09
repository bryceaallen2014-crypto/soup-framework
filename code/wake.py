import numpy as np
from scipy.special import j1
K=2*np.pi  # wavelength = 1
def run(Me,C,gam=0.2,kap=0.0,N=6000,seed=0,keep=None):
    rng=np.random.default_rng(seed)
    L=int(6*Me)+5
    hist=np.zeros((L,2)); w=np.exp(-np.arange(L)/Me)
    x=np.zeros(2); v=rng.normal(0,1e-3,2); traj=np.zeros((N,2))
    for n in range(N):
        hist=np.roll(hist,1,0); hist[0]=x
        d=x-hist[1:]; r=np.hypot(d[:,0],d[:,1])+1e-12
        g=(-K*j1(K*r)/r)[:,None]*d   # grad J0
        F=-C*(w[1:,None]*g).sum(0)
        v=v*(1-gam)+F-kap*x
        x=x+v; traj[n]=x
    return traj
if __name__=="__main__":
    for Me in [2,5,10,20,40]:
        for C in [0.002,0.005,0.01,0.02]:
            t=run(Me,C,N=1500)
            sp=np.linalg.norm(np.diff(t[-200:],axis=0),axis=1).mean()
            print(Me,C,round(sp,4))
