import numpy as np, json
N=240; th=0.15; C=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); x=np.arange(N)-N/2
def packet(c): g=np.exp(-(x-c)**2/(4*8**2)); p=np.stack([g,1j*g],1); return p/np.sqrt((np.abs(p)**2).sum())
L,R=packet(-30),packet(30)
def step(p,lam):
    p=p@C.T; p=np.stack([np.roll(p[:,0],1),np.roll(p[:,1],-1)],1)
    if lam: p=p*np.exp(-1j*lam*20*(np.abs(p)**2).sum(1))[:,None]
    return p
def evolve(ens,lam,T=300):
    ens=[e.copy() for e in ens]; out=[]
    for t in range(T+1):
        out.append(np.mean([(np.abs(e)**2).sum(1) for e in ens],0))
        ens=[step(e,lam) for e in ens]
    return np.array(out)
res={}
for lam in [0,0.01,0.1,1]:
    Z=evolve([L,R],lam); X=evolve([(L+R)/np.sqrt(2),(L-R)/np.sqrt(2)],lam)
    D=0.5*np.abs(Z-X).sum(1); res[lam]=float(D.max()); print('lam',lam,'max D %.3e'%D.max(),' D at t=50,150,300: %.2e %.2e %.2e'%(D[50],D[150],D[300]))
N1=res[0]<1e-10; N2=res[0.1]>1e-3 and res[1]>1e-3; r=res[0.01]/res[0.1]; N3=0.05<=r<=0.2
print('ratio',round(r,4),'N1',N1,'N2',N2,'N3',N3,'PASS',N1 and N2 and N3)
json.dump(dict(maxD=res,ratio=r,N=[bool(N1),bool(N2),bool(N3)]),open('linear_results.json','w'))
