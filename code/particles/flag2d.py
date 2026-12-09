import numpy as np, torch, json, sys
torch.set_default_dtype(torch.float64)
def run(Q,mu,N=96,L=None,iters=6,sep=0.0):
    ks=1.0; size=(ks/mu)**0.25; L=L or 10*size; h=2*L/N
    x=torch.linspace(-L+h/2,L-h/2,N); X,Y=torch.meshgrid(x,x,indexing='ij'); R=torch.sqrt(X**2+Y**2); th=torch.atan2(Y,X)
    def rot(i,j,n,x0=0.0):  # CP1 hedgehog in plane (i,j), winding n, centred at (x0,0)
        Rr=torch.sqrt((X-x0)**2+Y**2); tt=torch.atan2(Y,X-x0)
        f=torch.pi*torch.exp(-(Rr/(1.5*size))**2)   # profile f(0)=pi -> f(inf)=0
        U=torch.zeros(N,N,3,3,dtype=torch.complex128)
        for k in range(3): U[...,k,k]=1
        c=torch.cos(f/2); s=torch.sin(f/2); ph=torch.exp(1j*n*tt)
        U[...,i,i]=c; U[...,j,j]=c; U[...,i,j]=-s*torch.conj(ph); U[...,j,i]=s*ph
        return U
    if Q[0]==0: U=rot(1,2,Q[2])
    else: U=rot(0,2,1,x0=-sep)@rot(1,2,1,x0=sep)
    M=torch.view_as_real(U).clone().requires_grad_(True)
    def fields(M):
        Uc=torch.view_as_complex(M); Qm,_=torch.linalg.qr(Uc)
        P=[Qm[...,:,a:a+1]@torch.conj(Qm[...,:,a:a+1]).transpose(-1,-2) for a in range(3)]
        return P
    def d(P,ax): return (torch.roll(P,-1,ax)-torch.roll(P,1,ax))/(2*h)
    def df(P,ax): return (torch.roll(P,-1,ax)-P)/h
    def energy(M,ret=False):
        P=fields(M); E2=0; E4=0; V=0; Qs=[]
        for a in range(3):
            p=P[a]; p1=d(p,0); p2=d(p,1)
            q1=df(p,0); q2=df(p,1)
            E2=E2+0.5*torch.real(torch.einsum('...ij,...ji->...',q1,q1)+torch.einsum('...ij,...ji->...',q2,q2))
            F=torch.real(-1j*torch.einsum('...ii->...',p@(p1@p2-p2@p1)))
            E4=E4+ks*F**2; Qs.append((F.sum()*h*h/(2*np.pi)).item())
            V=V+mu*(1-torch.real(p[...,a,a]))
        E=(E2+E4+V).sum()*h*h
        return (E,Qs) if ret else E
    opt=torch.optim.LBFGS([M],lr=1,max_iter=1500,history_size=50,line_search_fn='strong_wolfe',tolerance_grad=1e-10,tolerance_change=1e-13)
    def cl():
        opt.zero_grad(); e=energy(M); e.backward(); return e
    E0,Q0=energy(M,True); print('init',E0.item(),Q0,flush=True)
    for _ in range(iters): opt.step(cl)
    E,Qs=energy(M,True); return E.item(),Qs
if __name__=='__main__':
    out=[]
    for beta in [float(b) for b in sys.argv[1:]]:
        mu=beta**2
        q=run((0,-1,1),mu); a=run((-1,-1,2),mu); s=run((0,-2,2),mu)
        row=dict(beta=beta,quark=q,adj=a,sext=s,r_adj=a[0]/q[0],r_sext=s[0]/q[0]); out.append(row); print(row,flush=True)
    json.dump(out,open(f'flag2d_scan_{sys.argv[1]}.json','w'),indent=1)
