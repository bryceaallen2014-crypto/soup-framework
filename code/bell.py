import numpy as np, json, math
V0=float(open('bell_V0c.txt').read()); n=512; Lx=80.0; dx=Lx/n; x=(np.arange(n)-n/2)*dx
X1,X2=np.meshgrid(x,x,indexing='ij'); k=2*np.pi*np.fft.fftfreq(n,dx); K1,K2=np.meshgrid(k,k,indexing='ij')
k0=4.0; w=3.0; s=0.3
V=V0*np.exp(-X1**2/(2*s**2))+V0*np.exp(-X2**2/(2*s**2))
g=lambda xx,c,kk: np.exp(-(xx-c)**2/(2*w*w)+1j*kk*xx)
L1,R1,L2,R2=g(X1,-18,k0),g(X1,18,-k0),g(X2,-18,k0),g(X2,18,-k0)
def norm(p): return p/np.sqrt((abs(p)**2).sum()*dx*dx)
rng=np.random.default_rng(5); Np=3000
def velocity(psi,p1,p2):
    F=np.fft.fft2(psi); d1=np.fft.ifft2(1j*K1*F); d2=np.fft.ifft2(1j*K2*F)
    den=np.where(abs(psi)<1e-14,1e-14,psi); v1=np.imag(d1/den); v2=np.imag(d2/den)
    fi=(p1-x[0])/dx; fj=(p2-x[0])/dx; i0=np.clip(np.floor(fi).astype(int),0,n-2); j0=np.clip(np.floor(fj).astype(int),0,n-2)
    ti=fi-i0; tj=fj-j0
    def bil(F): return (F[i0,j0]*(1-ti)*(1-tj)+F[i0+1,j0]*ti*(1-tj)+F[i0,j0+1]*(1-ti)*tj+F[i0+1,j0+1]*ti*tj)
    return np.clip(bil(v1),-100,100),np.clip(bil(v2),-100,100)
def run(psi0,start=None):
    psi=psi0.copy()
    if start is None:
        P=(abs(psi)**2).ravel(); P/=P.sum(); idx=rng.choice(P.size,Np,p=P)
        p1=x[idx//n]+rng.uniform(-dx/2,dx/2,Np); p2=x[idx%n]+rng.uniform(-dx/2,dx/2,Np)
    else: p1,p2=start[0].copy(),start[1].copy()
    st=(p1.copy(),p2.copy()); dt=0.01; half=np.exp(-0.5j*(K1**2+K2**2)*dt/2); pot=np.exp(-1j*V*dt)
    for step in range(int(9/dt)):
        a1,a2=velocity(psi,p1,p2)
        psin=np.fft.ifft2(half*np.fft.fft2(psi)); psin=psin*pot; psin=np.fft.ifft2(half*np.fft.fft2(psin))
        m1,m2=velocity(0.5*(psi+psin),p1+0.5*dt*a1,p2+0.5*dt*a2)
        p1=p1+dt*m1; p2=p2+dt*m2; psi=psin
    s1=np.sign(p1); s2=np.sign(p2)
    q=abs(psi)**2; Eq=(q[(X1>0)&(X2>0)].sum()+q[(X1<0)&(X2<0)].sum()-q[(X1>0)&(X2<0)].sum()-q[(X1<0)&(X2>0)].sum())/q.sum()
    return float(np.mean(s1*s2)),float(Eq),st,s1,s2
A=[0,np.pi/2]; B=[np.pi/4,-np.pi/4]
def chsh(Ed):
    best=0
    for sg in ((1,1,1,-1),(1,1,-1,1),(1,-1,1,1),(-1,1,1,1)):
        Sv=sg[0]*Ed[(0,0)]+sg[1]*Ed[(0,1)]+sg[2]*Ed[(1,0)]+sg[3]*Ed[(1,1)]
        best=max(best,abs(Sv))
    return best
res={'linked':{},'linked_grid':{},'product':{}}; starts={}; outs={}
for i,a in enumerate(A):
    for j,b in enumerate(B):
        psi0=norm(L1*L2+np.exp(1j*(a+b))*R1*R2)
        E,Eq,st,s1,s2=run(psi0); res['linked'][(i,j)]=E; res['linked_grid'][(i,j)]=Eq; starts[(i,j)]=st; outs[(i,j)]=s1
        psp=norm((L1+np.exp(1j*a)*R1)*(L2+np.exp(1j*b)*R2))
        Ep,_,_,_,_=run(psp); res['product'][(i,j)]=Ep
        print(i,j,round(E,3),round(Eq,3),round(Ep,3),flush=True)
# B3: same start positions as (a0,b0), change only b to b1
psi_alt=norm(L1*L2+np.exp(1j*(A[0]+B[1]))*R1*R2)
_,_,_,s1alt,_=run(psi_alt,start=starts[(0,0)])
flip=float(np.mean(s1alt!=outs[(0,0)]))
S_link=chsh(res['linked']); S_grid=chsh(res['linked_grid']); S_prod=chsh(res['product'])
out=dict(E_linked={str(k):v for k,v in res['linked'].items()},E_grid={str(k):v for k,v in res['linked_grid'].items()},
 E_product={str(k):v for k,v in res['product'].items()},S_linked=S_link,S_grid=S_grid,S_product=S_prod,flip_fraction=flip,
 B1='PASS' if S_link>=2.5 else 'FAIL',B2='PASS' if S_prod<=2.1 else 'FAIL',B3='PASS' if flip>=0.05 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('bell.json','w'),indent=1)
