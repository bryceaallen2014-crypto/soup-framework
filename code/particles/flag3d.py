import numpy as np, torch, json, sys, time
torch.set_default_dtype(torch.float64)
def seed(m,n,N,L,a):
    x=torch.linspace(-L,L,N); X,Y,Z=torch.meshgrid(x,x,x,indexing='ij')
    X,Y,Z=X/a,Y/a,Z/a; r2=X**2+Y**2+Z**2
    p1=(2*(X+1j*Y))/(1+r2); p0=((r2-1)+2j*Z)/(1+r2)
    A=p0**n; B=p1**m
    nrm=torch.sqrt(torch.abs(A)**2+torch.abs(B)**2)+1e-15; A=A/nrm; B=B/nrm
    U=torch.zeros(N,N,N,3,3,dtype=torch.complex128)
    U[...,0,0]=A; U[...,1,0]=B; U[...,0,1]=-torch.conj(B); U[...,1,1]=torch.conj(A); U[...,2,2]=1
    return U
def relax(m,n,N,L,a,iters,log):
    h=2*L/(N-1)
    M=torch.view_as_real(seed(m,n,N,L,a)).clone().requires_grad_(True)
    def proj(M):
        Q,_=torch.linalg.qr(torch.view_as_complex(M))
        return [Q[...,:,k:k+1]@torch.conj(Q[...,:,k:k+1]).transpose(-1,-2) for k in range(3)]
    def fd(P,ax): return (torch.roll(P,-1,ax)-P)/h
    def cd(P,ax): return (torch.roll(P,-1,ax)-torch.roll(P,1,ax))/(2*h)
    tr2=lambda A,B: torch.real(torch.einsum('...ij,...ji->...',A,B))
    def energy(M,info=False):
        P=proj(M); E2=0; E4=0
        for p in P:
            for ax in range(3):
                q=fd(p,ax); E2=E2+0.5*tr2(q,q)
            D=[cd(p,ax) for ax in range(3)]
            for (i,j) in ((0,1),(1,2),(2,0)):
                F=torch.real(-1j*torch.einsum('...ii->...',p@(D[i]@D[j]-D[j]@D[i])))
                E4=E4+F**2
        # boundary cells excluded (periodic roll artefacts): trim 1 layer
        s=(slice(1,-1),)*3
        E=(E2[s].sum()+E4[s].sum())*h**3
        if info:
            dev=torch.abs(P[2]-P[2][N//2*0,0,0]).amax().item()
            return E, (E2[s].sum()*h**3).item(), (E4[s].sum()*h**3).item(), dev
        return E
    opt=torch.optim.LBFGS([M],lr=1,max_iter=iters,history_size=30,line_search_fn='strong_wolfe',tolerance_grad=1e-9,tolerance_change=1e-12)
    def cl():
        opt.zero_grad(); e=energy(M); e.backward(); return e
    E0=energy(M,True); log(f'Q={m*n} init E={E0[0].item():.4f} E2={E0[1]:.4f} E4={E0[2]:.4f}')
    t=time.time(); opt.step(cl)
    E1=energy(M,True); log(f'Q={m*n} relaxed E={E1[0].item():.4f} E2={E1[1]:.4f} E4={E1[2]:.4f} P3dev={E1[3]:.3e} t={time.time()-t:.0f}s')
    return E1[0].item(),E1[1],E1[2],E1[3]
if __name__=='__main__':
    N=int(sys.argv[1]); L=float(sys.argv[2]); iters=int(sys.argv[3])
    f=open(f'flag3d_N{N}.log','a'); log=lambda s:(f.write(s+'\n'),f.flush(),print(s,flush=True))
    r1=relax(1,1,N,L,1.0,iters,log); r2=relax(2,1,N,L,1.3,iters,log)
    json.dump(dict(N=N,L=L,iters=iters,Q1=r1,Q2=r2,ratio=r2[0]/r1[0]),open(f'flag3d_N{N}.json','w'),indent=1)
    log(f'ratio E2/E1 = {r2[0]/r1[0]:.4f}')
