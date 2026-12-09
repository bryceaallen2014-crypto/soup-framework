import numpy as np, json, torch
from scipy.optimize import brentq
torch.set_default_dtype(torch.float64)
K=0.178
def params(h):
    def kap(lam):
        f0=(h+(h*h+4*lam*lam)**0.5)/(2*lam)
        ml2=(lam*(3*f0*f0-1)-2*h*f0)/2
        return np.sqrt(max(ml2,1e-12))/np.sqrt(3*f0*f0)-K, f0
    lam=brentq(lambda l: kap(l)[0],1e-4,200); return lam,kap(lam)[1]
def string(m2,ns,h,lam,f0,N=700):
    mB=np.sqrt(3)*f0; mx=K*mB
    R=16/mx; r=torch.linspace(R/N,R,N); dr=float(r[1]-r[0]); rm=0.5*(r[1:]+r[:-1])
    fs=[]
    for n in ns:
        init=f0*np.tanh(mx*r.numpy())**abs(n) if n!=0 else f0*np.ones(N)
        fs.append(torch.tensor(init).requires_grad_(True))
    a=torch.tensor(1-np.exp(-(mB*r.numpy())**2/2)).requires_grad_(True)
    Vv=lambda F: sum((lam/4)*(x**2-1)**2 for x in F)+h*(1-F[0]*F[1]*F[2])
    V0=Vv([torch.tensor(f0)]*3)
    def E():
        A=torch.cat([torch.zeros(1),a[1:-1],torch.ones(1)]); ap=(A[1:]-A[:-1])/dr; Am=0.5*(A[1:]+A[:-1])
        d=0.5*m2*(ap/rm)**2; Fm=[]
        for n,f in zip(ns,fs):
            F=torch.cat([(torch.zeros(1) if n!=0 else f[:1]),f[1:-1],torch.full((1,),f0)])
            fp=(F[1:]-F[:-1])/dr; fm=0.5*(F[1:]+F[:-1]); Fm.append(fm)
            d=d+fp**2+n**2*fm**2*(1-Am)**2/rm**2
        d=d+Vv(Fm)-V0
        return 2*np.pi*torch.sum(rm*d)*dr
    opt=torch.optim.LBFGS(fs+[a],lr=1,max_iter=3000,tolerance_grad=1e-14,tolerance_change=1e-16,history_size=60,line_search_fn='strong_wolfe')
    def cl():
        opt.zero_grad(); e=E(); e.backward(); return e
    for _ in range(4): opt.step(cl)
    return E().item()
rows=[]
for h in (0.005,0.01,0.02,0.04,0.08,0.16):
    lam,f0=params(h)
    sf=string(4/3,(0,-1,1),h,lam,f0); sa=string(4.0,(-1,-1,2),h,lam,f0); ss=string(16/3,(0,-2,2),h,lam,f0)
    rows.append(dict(h=h,lam=lam,f0=f0,fund=sf,adj=sa,sext=ss,r_adj=sa/sf,r_sext=ss/sf)); print(rows[-1],flush=True)
json.dump(rows,open('junction_scan.json','w'),indent=1)
