import numpy as np, json
def win(d,R,w=1.5): return 0.5*(1-np.tanh((d-R)/w))
# ---- D1
def chain(jump,N=900,d=0.4):
    n=np.arange(N-1); th=np.where(n<N//2,0,jump)
    t=1+d*np.cos(2*np.pi*n/3+th); H=np.diag(-t,1); H=H+H.T
    e,v=np.linalg.eigh(H); rho=(v[:,:N//3]**2).sum(1)
    Q=[sum(win(abs(np.arange(N)-N//2),R,3)*(rho-1/3)) for R in (60,90,120)]
    return float(np.mean(Q))
D1={f'{j:.3f}':chain(j) for j in (2*np.pi/3,4*np.pi/3)}
def junction_theta(x,y,c1,c2):
    a1=np.arctan2(y-c1[1],x-c1[0]); a2=np.arctan2(y-c2[1],x-c2[0]); th=a1-a2
    return np.round(th/(2*np.pi/3))*(2*np.pi/3)
# ---- D2a honeycomb Kekule
def honey(L=36,D0=0.6):
    s3=np.sqrt(3); a1=np.array([s3,0]); a2=np.array([s3/2,1.5]); s=[np.array([0,1.]),np.array([s3/2,-.5]),np.array([-s3/2,-.5])]
    K=np.array([4*np.pi/(3*s3),0]); G=2*K
    idx=lambda i,j,sub: 2*((i%L)*L+(j%L))+sub; N=2*L*L
    Lx,Ly=L*a1,L*a2
    c1=(L/4)*a1+(L/2)*a2; c2=(3*L/4)*a1+(L/2)*a2
    H=np.zeros((N,N),complex); pos=np.zeros((N,2))
    nb=[(0,0),(1,-1),(0,-1)]  # B at A+s_j : cells
    for i in range(L):
        for j in range(L):
            r=i*a1+j*a2; pos[idx(i,j,0)]=r; pos[idx(i,j,1)]=r+s[0]
            th=junction_theta(*r,c1,c2)
            for jj,(di,dj) in enumerate(nb):
                Delta=D0*np.exp(1j*th)
                dt=(Delta*np.exp(1j*K@s[jj])*np.exp(1j*G@r)); t=-1-2*np.real(dt)/3
                H[idx(i+di,j+dj,1),idx(i,j,0)]+=t
    H=H+H.conj().T
    # check B positions consistent: B(i,j)=A(i,j)+s0; A(i,j)+s1 = A(i+1,j-1)+s0 ; A+s2 = A(i,j-1)+s0
    e,v=np.linalg.eigh(H); occ=np.abs(v[:,:N//2])**2; rho=occ.sum(1)
    def mind(p,c):
        best=1e9
        for m in (-1,0,1):
            for n in (-1,0,1): best=np.minimum(best,np.linalg.norm(p-c-m*Lx-n*Ly,axis=1))
        return best
    d=mind(pos,c1); Q=[float(sum(win(d,R)*(rho-0.5))) for R in (5,6,7,8)]
    gap=float(e[N//2]-e[N//2-1]); return Q,gap,[float(x) for x in e[N//2-3:N//2+3]]
# ---- D2b triangular balls
def tri(L=36,V=2.0):
    a1=np.array([1,0.]); a2=np.array([.5,np.sqrt(3)/2]); N=L*L; idx=lambda i,j:(i%L)*L+(j%L)
    Lx,Ly=L*a1,L*a2; c1=(L/4)*a1+(L/2)*a2; c2=(3*L/4)*a1+(L/2)*a2
    H=np.zeros((N,N)); pos=np.zeros((N,2))
    for i in range(L):
        for j in range(L):
            r=i*a1+j*a2; pos[idx(i,j)]=r; c=(i-j)%3
            H[idx(i,j),idx(i,j)]=V*np.cos(junction_theta(*r,c1,c2)+2*np.pi*c/3)
            for di,dj in ((1,0),(0,1),(-1,1)): H[idx(i,j),idx(i+di,j+dj)]=H[idx(i+di,j+dj),idx(i,j)]=-1
    e,v=np.linalg.eigh(H); rho=(v[:,:N//3]**2).sum(1)
    def mind(p,c):
        best=1e9
        for m in (-1,0,1):
            for n in (-1,0,1): best=np.minimum(best,np.linalg.norm(p-c-m*Lx-n*Ly,axis=1))
        return best
    d=mind(pos,c1); Q=[float(sum(win(d,R)*(rho-1/3))) for R in (5,6,7,8)]
    return Q,float(e[N//3]-e[N//3-1])
Qa,gapa,ea=honey(); Qb,gapb=tri()
fm=lambda q:(np.mean(q))%1
near3=lambda x: min(abs(x-1/3),abs(x-2/3))<0.05
out=dict(D1={k:(v,v%1) for k,v in D1.items()},D1_pass=all(near3(v%1) for v in D1.values()),
 D2a_Q=Qa,D2a_mod1=fm(Qa),D2a_gap_at_fermi=gapa,D2a_levels=ea,D2a='PASS' if near3(fm(Qa)) else 'FAIL',
 D2b_Q=Qb,D2b_mod1=fm(Qb),D2b_gap=gapb,D2b='PASS' if near3(fm(Qb)) else 'FAIL')
print(json.dumps(out,indent=1,default=float)); json.dump(out,open('fraccharge.json','w'),indent=1,default=float)
