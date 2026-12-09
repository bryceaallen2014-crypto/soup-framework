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
    P1q=float(q[X1>0].sum()/q.sum())
    return float(np.mean(s1>0)),P1q,st,s1,s2

import sys
out={}
for a in (0.0,np.pi/2):
    for b in (np.pi/4,-np.pi/4,0.0,np.pi/2):
        psi0=norm(L1*L2+np.exp(1j*(a+b))*R1*R2)
        Pt,Pq,_,_,_=run(psi0); out[f"{a:.4f}|{b:.4f}"]=dict(P_traj=Pt,P_grid=Pq); print(a,b,Pt,Pq,flush=True)
res={}
for a in ("0.0000","1.5708"):
    vals=[v for k,v in out.items() if k.startswith(a)]
    dq=max(v['P_grid'] for v in vals)-min(v['P_grid'] for v in vals); dt_=max(v['P_traj'] for v in vals)-min(v['P_traj'] for v in vals)
    res[a]=dict(grid_spread=dq,traj_spread=dt_)
N1=all(r['grid_spread']<1e-6 for r in res.values()); N2=all(r['traj_spread']<=0.039 for r in res.values())
final=dict(runs=out,spreads=res,N1='PASS' if N1 else 'FAIL',N2='PASS' if N2 else 'FAIL',T1='PASS' if N1 and N2 else 'FAIL')
print(json.dumps(final,indent=1)); json.dump(final,open('nosignal.json','w'),indent=1)
