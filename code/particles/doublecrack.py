import numpy as np, json, torch
torch.set_default_dtype(torch.float64)
def vortex(kappa,n,N=700):
    g=1.0; v=1.0; lam=2*g**2*kappa**2
    mB=np.sqrt(2)*g*v; mx=np.sqrt(lam)*v
    R=16/min(mB,mx); r=torch.linspace(R/N,R,N); dr=float(r[1]-r[0])
    f=torch.tensor(np.tanh(mx*r.numpy())**n).requires_grad_(True)
    a=torch.tensor(n*(1-np.exp(-(mB*r.numpy())**2/2))).requires_grad_(True)
    opt=torch.optim.LBFGS([f,a],lr=1,max_iter=3000,tolerance_grad=1e-14,tolerance_change=1e-16,history_size=60,line_search_fn='strong_wolfe')
    def E():
        F=torch.cat([torch.zeros(1),f[1:-1],torch.ones(1)]); A=torch.cat([torch.zeros(1),a[1:-1],torch.full((1,),float(n))])
        fp=(F[1:]-F[:-1])/dr; ap=(A[1:]-A[:-1])/dr; rm=0.5*(r[1:]+r[:-1]); Fm=0.5*(F[1:]+F[:-1]); Am=0.5*(A[1:]+A[:-1])
        d=0.5*(ap/(g*rm))**2+v**2*fp**2+v**2*Fm**2*(n-Am)**2/rm**2+(lam/4)*v**4*(Fm**2-1)**2
        return 2*np.pi*torch.sum(rm*d)*dr
    def cl():
        opt.zero_grad(); e=E(); e.backward(); return e
    for _ in range(4): opt.step(cl)
    return E().item()
out={}
for k in (0.157,0.178,0.199,1/np.sqrt(2)):
    s1=vortex(k,1); s2=vortex(k,2); print(k,s1,s2,s2/s1,flush=True); out[f'{k:.3f}']=dict(sigma1=s1,sigma2=s2,ratio=s2/s1)
c=out['0.178']['ratio']
R=dict(rows=out,D1='PASS' if 2.03<=c<=2.75 else 'FAIL',solver_check_bps_ratio=out[f'{1/np.sqrt(2):.3f}']['ratio'])
json.dump(R,open('doublecrack.json','w'),indent=1); print(json.dumps(R,indent=1))
