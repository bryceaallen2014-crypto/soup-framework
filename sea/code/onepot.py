import numpy as np
g=np.random.default_rng(1); R=1000; dt=0.01      # time in units 1/b
def pois(x): return np.where(x<1e7,g.poisson(np.minimum(x,1e7)),x+np.sqrt(x)*g.standard_normal(x.shape))
def run(cb,N):
    L=np.zeros(R);M=np.zeros(R);S=np.zeros(R);D=np.zeros(R);big=np.zeros(R,bool);t=-7.;done=np.full(R,np.nan)
    while np.isnan(done).any():
        p=np.exp(t)*(np.exp(dt)-1); q=np.exp(cb*dt)-1
        a,b_=pois(np.full(R,p/2)),pois(np.full(R,p/2)); 
        dL,dM=pois(L*q),pois(M*q)
        L,M=np.where(big,L,L+a+dL),np.where(big,M,M+b_+dM)
        nD=D*(1+q)+np.sqrt(S*q+p)*g.standard_normal(R); nS=S*(1+q)+p
        S,D=np.where(big,nS,0),np.where(big,nD,0)
        new=(~big)&(L+M>1e9); S[new]=(L+M)[new]; D[new]=(L-M)[new]; big|=new; t+=dt
        tot=np.where(big,S,L+M); dif=np.where(big,D,L-M); f=np.isnan(done)&(tot>=N); done[f]=np.abs(dif[f])/tot[f]
    return done,t
for N in (1e6,1e20,1e83):
    print('N=%.0e'%N)
    for cb in (.5,.8,.9,.93,.95,.97,1,1.1,1.5,2,3):
        d,t=run(cb,N); print('  c/b=%.2f leftover median %.1e, 10th percentile %.1e, runs >=1e-4: %3.0f%%, time %.0f/b'%(cb,np.median(d),np.quantile(d,.1),100*np.mean(d>=1e-4),t))
for b in (40,150): print('burst lasts ~%.1f expansion times (b=%d)'%(191/b,b))
for T in (1e13,1e14,1e15): print('warped-stem shortcut grain -> %.0e GeV: %.0e ; needed ~%.0e'%(T,5.8e18/T,2e26))
