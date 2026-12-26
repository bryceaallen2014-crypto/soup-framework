import numpy as np
from math import pi,sqrt,log
C=np.roll(np.eye(3),1,0)
def sols(m,n):                       # m light->heavy; returns unitary matrices (columns light->heavy), check error
    out=[];err=0
    for s1 in(1,-1):
        for s2 in(1,-1):
            r=np.sqrt(np.array(m))*np.array([s1,s2,1]);M=r.sum()/3;l=r/M;D2=(l**2).sum()-6
            if D2<0: continue
            for a in(np.arange(n)+.5)*2*pi/n:
                d=sqrt(2*D2/3)*np.cos(a+2*pi*np.arange(3)/3);A=1+d
                c=(l.prod()-A.prod()+1.5)*sqrt(2)
                if abs(c)>1: continue
                for sg in(1,-1):
                    z=np.exp(1j*sg*np.arccos(c)/3)/sqrt(2);S=np.diag(A)+z*C+np.conj(z)*C.T
                    w,V=np.linalg.eigh(S);o=np.argsort(abs(w));err=max(err,abs(abs(w[o])-np.sort(abs(l))).max())
                    out.append(V[:,o])
    return np.array(out),err,D2
n=360
U,e1,_=sols([1.23e-3,.62,168.3],n);D,e2,_=sols([2.67e-3,.0532,2.84],n)
print('solutions up',len(U),'down',len(D),'mass check',e1,e2)
V=np.einsum('aji,bjk->abik',U.conj(),D);a=abs(V)
us,cb,ub=a[...,0,1],a[...,1,2],a[...,0,2]
J=abs((V[...,0,1]*V[...,1,2]*V[...,0,2].conj()*V[...,1,1].conj()).imag)
big=np.max([us,cb,ub],0);print('Q1 median largest mixing %.3f; share of solutions below 0.3: %.4f'%(np.median(big),(big<.3).mean()))
print('   medians us %.3f cb %.3f ub %.3f'%tuple(map(np.median,(us,cb,ub))))
def dist(t): return np.max([abs(np.log(us/t[0])),abs(np.log(cb/t[1])),abs(np.log(ub/t[2]))],0)
T=(.225,.0418,.0037);d=dist(T);i=np.unravel_index(d.argmin(),d.shape)
print('Q2 best worst-factor %.2f: us %.3f cb %.4f ub %.5f J %.1e'%(np.exp(d[i]),us[i],cb[i],ub[i],J[i]))
ok=(d<log(1.25));print('   solutions within 1.25 on V:',ok.sum(),'and J within 1.5:',(ok&(abs(np.log(np.maximum(J,1e-12)/3.1e-5))<log(1.5))).sum())
rng=np.random.default_rng(0);k=0;N=150
for _ in range(N):
    t=np.exp([rng.uniform(log(.01),0),rng.uniform(log(.01),0),rng.uniform(log(.001),0)]);k+=dist(t).min()<log(1.25)
print('   control: random targets hit %.0f%%'%(100*k/N))
