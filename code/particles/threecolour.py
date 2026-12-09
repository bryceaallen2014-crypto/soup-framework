import numpy as np, json, torch, sys
torch.set_default_dtype(torch.float64)
s3=np.sqrt(3)
def string(m2,ns,kappa,N):
    lam=3*kappa**2; mB=np.sqrt(3); mx=np.sqrt(lam)
    R=16/min(mB,mx); r=torch.linspace(R/N,R,N); dr=float(r[1]-r[0])
    active=[n for n in ns if n!=0]
    fs=[torch.tensor(np.tanh(mx*r.numpy())**abs(n)).requires_grad_(True) for n in active]
    a=torch.tensor(1-np.exp(-(mB*r.numpy())**2/2)).requires_grad_(True)
    opt=torch.optim.LBFGS(fs+[a],lr=1,max_iter=3000,tolerance_grad=1e-14,tolerance_change=1e-16,history_size=60,line_search_fn='strong_wolfe')
    rm=0.5*(r[1:]+r[:-1])
    def E():
        A=torch.cat([torch.zeros(1),a[1:-1],torch.ones(1)]); ap=(A[1:]-A[:-1])/dr; Am=0.5*(A[1:]+A[:-1])
        d=0.5*m2*(ap/rm)**2
        for n,f in zip(active,fs):
            F=torch.cat([torch.zeros(1),f[1:-1],torch.ones(1)]); fp=(F[1:]-F[:-1])/dr; Fm=0.5*(F[1:]+F[:-1])
            d=d+fp**2+n**2*Fm**2*(1-Am)**2/rm**2+(lam/4)*(Fm**2-1)**2
        return 2*np.pi*torch.sum(rm*d)*dr
    def cl():
        opt.zero_grad(); e=E(); e.backward(); return e
    for _ in range(4): opt.step(cl)
    return E().item()
out={}
for N in (700,1400):
    for k in (0.157,0.178,0.199):
        sf=string(4/3,(0,-1,1),k,N); sa=string(4.0,(-1,-1,2),k,N)
        out[f'N{N}_k{k}']=dict(fund=sf,adj=sa,ratio=sa/sf); print(N,k,sf,sa,sa/sf,flush=True)
c=out['N1400_k0.178']['ratio']
R=dict(rows=out,T1='PASS' if 2.03<=c<=2.75 else 'FAIL')
json.dump(R,open('threecolour.json','w'),indent=1); print(json.dumps(R,indent=1))
