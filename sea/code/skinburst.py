import numpy as np
v=1/np.sqrt(3)
# H0=1 at zero strain. e=strain. comoving relief radius since zero strain and expansion rate, as functions of e
def geo(mode):
    if mode=='R': return (lambda e:v*(np.exp(e)-1)), (lambda e:np.exp(-2*e))      # a=e^e, H=a^-2, dr=v da/(a^2 H)=v da
    return (lambda e:v*(1-np.exp(-e))), (lambda e:np.ones_like(e))
def kjma(mode,m,n0):
    r,H=geo(mode); e=np.linspace(0,12,24001)**1.0; de=e[1]; w=n0*m*np.maximum(e,1e-9)**(m-1)*de; R=r(e); 
    I=4*np.pi/3*(R**3*np.cumsum(w)-3*R**2*np.cumsum(w*R)+3*R*np.cumsum(w*R*R)-np.cumsum(w*R**3)); p=w*np.exp(-np.clip(I,0,700)); c=np.cumsum(p); return c[-1],e[np.searchsorted(c,c[-1]/2)]
def tune(m,eb,mode):
    lo,hi=-40,60
    for _ in range(45):
        x=(lo+hi)/2; lo,hi=(x,hi) if kjma(mode,m,np.exp(x))[1]>eb else (lo,x)
    return np.exp(x)
def sim(mode,m,n0,V,ncand,seed):
    g=np.random.default_rng(seed); r,H=geo(mode); L=V**(1/3); e=(np.cumsum(g.exponential(size=ncand))/V/n0)**(1/m); R=r(e); X=g.random((ncand,3))*L
    O=np.empty((ncand,3)); Ro=np.empty(ncand); k=0; idx=[]
    for i in range(ncand):
        if k:
            d=np.abs(O[:k]-X[i]); d=np.minimum(d,L-d)
            if ((d*d).sum(1)<(R[i]-Ro[:k])**2).any(): continue
        O[k]=X[i];Ro[k]=R[i];k+=1;idx.append(i)
    return np.array(idx),e
if __name__=='__main__':
    for mode in 'RI':
        print('mode',mode)
        for m in (2,5,10,20):
            for eb in (.3,1,3):
                if mode=='R': n0=tune(m,eb,mode)
                else: n0=tune(m,eb,'R')
                N=[];C=[];G=[];D=[]
                for s in range(3):
                    n=kjma('R',m,n0)[0]; V=400/n; idx,e=sim(mode,m,n0,V,120000 if mode=='R' else 40000,s)
                    few=(idx<12000 if mode=='R' else idx<4000).sum(); N.append(len(idx)); G.append(len(idx)/max(few,1)-1); em=e[idx[len(idx)//2]]; H=geo(mode)[1](em)
                    C.append(len(idx)/V*(v/(np.exp(em)*H))**3); D.append(em)
                b=m/np.mean(D); print(f' m={m:2d} strain {np.mean(D):.2f} openings {np.mean(N):7.0f} 10x more points -> +{100*np.mean(G):.1f}%  per patch {np.mean(C):9.3g} +-{np.std(C):.1g}  formula {b**3/8/np.pi:9.3g} ratio {np.mean(C)/(b**3/8/np.pi):.2f}',flush=True)
