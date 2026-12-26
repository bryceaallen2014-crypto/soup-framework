import numpy as np
from itertools import product
pi=np.pi
# running masses at m_Z (GeV), approximate literature values; pole masses for leptons
mz=dict(u=1.23e-3,d=2.67e-3,s=.0532,c=.62,b=2.84,t=168.3,e=.4831e-3,mu=.10177,tau=1.7286)
pole=dict(e=.000511,mu=.10566,tau=1.77686)
def run(Et):
    n=20000;t=np.linspace(np.log(91.19),np.log(Et),n);h=t[1]-t[0]
    ks=list(mz);y=np.array([mz[k]/174.1 for k in ks])
    ai=np.array([59.0,29.6,8.47]);b=np.array([4.1,-19/6,-7])
    for i in range(n-1):
        g=4*pi/(ai-b*(t[i]-t[0])/(2*pi))
        T=3*sum(y[j]**2 for j in range(6))+sum(y[6:]**2);d=np.zeros(9)
        for j,k in enumerate(ks):
            if k in('u','c','t'): p={'u':'d','c':'s','t':'b'}[k]; d[j]=T+1.5*(y[j]**2-y[ks.index(p)]**2)-.85*g[0]-2.25*g[1]-8*g[2]
            elif k in('d','s','b'): p={'d':'u','s':'c','b':'t'}[k]; d[j]=T+1.5*(y[j]**2-y[ks.index(p)]**2)-.25*g[0]-2.25*g[1]-8*g[2]
            else: d[j]=T+1.5*y[j]**2-2.25*g[0]-2.25*g[1]
        y=y*np.exp(d*h/(16*pi**2))
    return dict(zip(ks,y*174.1))
Et=[5.8e18,1.2209e19,2.435e18];hi={E:run(E) for E in Et}
print('T-A')
res={}
for k in('e','mu','tau'):
    r=[np.log(R/m)/np.log(T/B) for T,B,R in product(Et,[91.19,174.1,246.2],[168.3,174.1,246.2]) for m in(pole[k],mz[k],hi[T][k])]
    res[k]=r;print(k,'min %.4f max %.4f mean %.4f'%(min(r),max(r),np.mean(r)))
L=np.log(5.8e18/174.1);w=np.log(3)/L
fr=sorted({p/q for q in range(1,7) for p in range(q+1)})
x=np.linspace(0,.5,500001);near=np.min([abs(x-f) for f in fr],0)
print('T-B allowance +-%.4f chance %.3f'%(w,(near<=w).mean()))
obs=abs(np.log(174.1/pole['e'])/L-1/3);print(' at observed closeness %.4f chance %.3f (no prefactor allowed, one convention)'%(obs,(near<=obs).mean()))
print('T-C');
for k in('mu','tau'):
    g=np.log(174.1/pole[k])/L;print(k,'%.4f nearest third off by %.4f = factor %.1f in mass'%(g,abs(g-round(3*g)/3),np.exp(L*abs(g-round(3*g)/3))))
print(' electron mass if exactly 1/3: %.4f MeV'%(174.1e3*np.exp(-L/3)))
print('T-D');rng=np.random.default_rng(1);ns=np.arange(2,13)
for name,src in(('mZ',mz),('grain',hi[5.8e18])):
    g=np.array([np.log(174.1/src[k])/L for k in mz]);
    S=np.cos(2*pi*np.outer(ns,g)).mean(1)
    q=rng.uniform(min(g.min(),0),g.max(),(200000,9));M=np.max([np.cos(2*pi*n*q).mean(1) for n in ns],0)
    print(name,{k:round(v,3) for k,v in zip(mz,g)},'best n',ns[S.argmax()],'S %.3f p %.4f'%(S.max(),(M>=S.max()).mean()))
