import numpy as np, json, torch
torch.set_default_dtype(torch.float64)
hc=0.1973
def vortex(g,v,lam,N=1500):
    mB=np.sqrt(2)*g*v; mx=np.sqrt(lam)*v
    # scale lengths by 1/v so numbers are O(1)
    R=14/min(mB,mx); r=torch.linspace(R/N,R,N); dr=float(r[1]-r[0])
    f=torch.tensor(np.tanh(mx*r.numpy())).requires_grad_(True)
    a=torch.tensor(1-np.exp(-(mB*r.numpy())**2/2)).requires_grad_(True)
    opt=torch.optim.LBFGS([f,a],lr=1,max_iter=5000,tolerance_grad=1e-14,tolerance_change=1e-16,history_size=50,line_search_fn='strong_wolfe')
    def E():
        F=torch.cat([torch.zeros(1),f[1:-1],torch.ones(1)]); A=torch.cat([torch.zeros(1),a[1:-1],torch.ones(1)])
        fp=(F[1:]-F[:-1])/dr; ap=(A[1:]-A[:-1])/dr; rm=0.5*(r[1:]+r[:-1]); Fm=0.5*(F[1:]+F[:-1]); Am=0.5*(A[1:]+A[:-1])
        dens=0.5*(ap/(g*rm))**2+v**2*fp**2+v**2*Fm**2*(1-Am)**2/rm**2+(lam/4)*v**4*(Fm**2-1)**2
        return 2*np.pi*torch.sum(rm*dens)*dr
    def closure():
        opt.zero_grad(); e=E(); e.backward(); return e
    for _ in range(6): opt.step(closure)
    return float(E())
bps=vortex(1.0,1.0,2.0)/(2*np.pi)
mB=hc/0.175; mx=hc/0.983
out={}
for name,fn in (('2pi',lambda gs:2*np.pi/gs),('4pi',lambda gs:4*np.pi/gs)):
    for a_s in (0.3,0.5,1.0):
        gs=np.sqrt(4*np.pi*a_s); g=fn(gs); v=mB/(np.sqrt(2)*g); lam=(mx/v)**2
        s=vortex(g,v,lam); out[f'{name}_as{a_s}']=dict(g=g,v=v,lam=lam,sigma=s,sqrt_sigma=np.sqrt(s),ratio=s/0.1764)
p=out['2pi_as0.5']
R=dict(bps_check=bps,rows=out,S1='PASS' if 1/1.5<p['ratio']<1.5 else 'FAIL')
json.dump(R,open('secondscale.json','w'),indent=1,default=float); print(json.dumps(R,indent=1,default=float))
