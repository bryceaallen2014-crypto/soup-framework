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
    return float(np.mean(s1*s2)),float(Eq),float(np.mean(s1>0)),s1,s2

I2=np.eye(2); Xp=np.array([[0,1],[1,0]]); Zp=np.diag([1,-1]); Pd={'I':I2,'X':Xp,'Z':Zp}
def op(st):
    m=np.array([[1.0]])
    for ch in st: m=np.kron(m,Pd[ch])
    return m
Pr=np.eye(32)
for st in ['XZZXI','IXZZX','XIXZZ','ZXIXZ']: Pr=Pr@(np.eye(32)+op(st))/2
z=np.zeros(32); z[0]=1; C0=Pr@z; C0/=np.linalg.norm(C0); C1=op('XXXXX')@C0; ZL=op('ZZZZZ')
sea0=(np.kron(C0,C0)+np.kron(C1,C1))/np.sqrt(2)
def gate(t): return ((np.eye(32)+ZL)/2+np.exp(1j*t)*(np.eye(32)-ZL)/2)
basis=[C0,C1]
results={}; fid=[]
A=[0,np.pi/2]; B=[np.pi/4,-np.pi/4]
for i,a in enumerate(A):
    for j,b in enumerate(B):
        sea=np.kron(gate(a),gate(b))@sea0                        # settings act on own patch only
        c=np.array([[np.vdot(np.kron(basis[p],basis[q]),sea) for q in (0,1)] for p in (0,1)])   # decode from balls
        intended=np.array([[1,0],[0,np.exp(1j*(a+b))]])/np.sqrt(2); fid.append(float(np.abs(c-intended).max()))
        phiL=[L1,L2]; phiR=[R1,R2]
        psi0=norm(c[0,0]*L1*L2+c[0,1]*L1*R2+c[1,0]*R1*L2+c[1,1]*R1*R2)
        E,Eq,P1,_,_=run(psi0); results[(i,j)]=dict(E=E,Eq=Eq,P1=P1); print(i,j,E,Eq,P1,flush=True)
Ed={k:v['E'] for k,v in results.items()}
S=max(abs(s1*Ed[(0,0)]+s2*Ed[(0,1)]+s3*Ed[(1,0)]+s4*Ed[(1,1)]) for s1,s2,s3,s4 in ((1,1,1,-1),(1,1,-1,1),(1,-1,1,1),(-1,1,1,1)))
spread=[abs(results[(i,0)]['P1']-results[(i,1)]['P1']) for i in (0,1)]
out=dict(decode_max_err=max(fid),results={str(k):v for k,v in results.items()},S=S,P1_spread=spread,
 T3a='PASS' if max(fid)<1e-9 else 'FAIL',T3b='PASS' if S>=2.5 else 'FAIL',T3c='PASS' if max(spread)<=0.039 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('t3.json','w'),indent=1)
