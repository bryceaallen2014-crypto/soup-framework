import numpy as np, json
s3=np.sqrt(3)
a=[np.array([0,1.]),np.array([s3/2,-.5]),np.array([-s3/2,-.5])]          # A->B nn vectors
b=[a[1]-a[2],a[2]-a[0],a[0]-a[1]]                                         # nnn vectors
def Hk(k,t2,phi,M):
    d1=sum(np.cos(k@v) for v in a); d2=sum(np.sin(k@v) for v in a)
    e0=2*t2*np.cos(phi)*sum(np.cos(k@v) for v in b); dz=M-2*t2*np.sin(phi)*sum(np.sin(k@v) for v in b)
    return np.array([[e0+dz,-(d1-1j*d2)],[-(d1+1j*d2),e0-dz]])
def chern(t2,phi,M,N=60):
    A1=np.array([s3,0]); A2=np.array([s3/2,1.5])
    B=2*np.pi*np.linalg.inv(np.array([A1,A2])).T
    U=np.zeros((N,N,2),complex)
    for i in range(N):
        for j in range(N):
            k=i/N*B[:,0]+j/N*B[:,1]; e,v=np.linalg.eigh(Hk(k,t2,phi,M)); U[i,j]=v[:,0]
    C=0
    for i in range(N):
        for j in range(N):
            u1=U[i,j];u2=U[(i+1)%N,j];u3=U[(i+1)%N,(j+1)%N];u4=U[i,(j+1)%N]
            C+=np.angle(np.vdot(u1,u2)*np.vdot(u2,u3)*np.vdot(u3,u4)*np.vdot(u4,u1))
    return C/(2*np.pi)
H1={str(p):round(chern(0.1,*p),4) for p in [(np.pi/2,0),(-np.pi/2,0),(np.pi/2,0.3)]}
c=list(H1.values()); H1ok=all(abs(abs(x)-1)<1e-3 for x in c) and np.sign(c[0])==-np.sign(c[1])
H3=round(chern(0.1,0,0.3),4); H3ok=abs(H3)<1e-3
# zigzag ribbon: real space in y (W unit cells), Bloch in x (period sqrt3)
def ribbon(kx,W=60,t2=0.1,phi=np.pi/2,M=0):
    # sites: A_n at y=1.5n, B_n at y=1.5n+1 ; x offsets: A at 0, B at 0 (B directly above A via a[0]) within cell n
    N=2*W; H=np.zeros((N,N),complex); pos={}
    sites=[]
    for n in range(W):
        sites.append(('A',n,np.array([0,1.5*n]))); sites.append(('B',n,np.array([0,1.5*n+1])))
    # generic construction: for each pair of sites and lattice shift m*sqrt3 in x, add hopping if distance matches
    for i,(si,ni,ri) in enumerate(sites):
        for j,(sj,nj,rj) in enumerate(sites):
            for m in range(-2,3):
                for half in (0,0.5):
                    pass
    return None
# simpler ribbon via explicit vectors: cell n holds A(n),B(n); x-period sqrt3, with half-shift alternation handled by
# placing rows: A_n at (sx_n, 1.5n), B_n at (sx_n, 1.5n+1), sx_n = (n%2)*s3/2.
def ribbon2(kx,W=60,t2=0.1,phi=np.pi/2,M=0):
    P=[];S=[]
    for n in range(W):
        sx=(n%2)*s3/2; P+= [np.array([sx,1.5*n]),np.array([sx,1.5*n+1])]; S+=['A','B']
    P=np.array(P); N=len(P); H=np.zeros((N,N),complex)
    for i in range(N):
        H[i,i]=M if S[i]=='A' else -M
        for j in range(N):
            for m in range(-3,4):
                d=P[j]+np.array([m*s3,0])-P[i]; r=np.hypot(*d)
                if abs(r-1)<1e-6: H[i,j]+=-1*np.exp(1j*kx*d[0])
                elif abs(r-s3)<1e-6 and S[i]==S[j]:
                    # sign: +phi if d is one of b (for A) / -b (for B)
                    sgn=None
                    for v in b:
                        if np.allclose(d,v): sgn=1
                        if np.allclose(d,-v): sgn=-1
                    if S[i]=='B': sgn=-sgn
                    H[i,j]+=t2*np.exp(1j*sgn*phi)*np.exp(1j*kx*d[0])
    return H,P
ks=np.linspace(-np.pi/s3,np.pi/s3,401); E=0.0; modes=[]
prev=None
bands=[]
for kx in ks:
    H,P=ribbon2(kx); e,v=np.linalg.eigh(H); bands.append((e,v))
y=P[:,1]
# find crossings of E=0 by each band index, record edge (mean y) and velocity sign
cross=[]
for n in range(len(bands[0][0])):
    en=np.array([bb[0][n] for bb in bands])
    for i in range(len(ks)-1):
        if (en[i]-E)*(en[i+1]-E)<0:
            vel=np.sign(en[i+1]-en[i]); w=np.abs(bands[i][1][:,n])**2; ym=(w*y).sum()
            cross.append(dict(k=float(ks[i]),vel=int(vel),edge='bottom' if ym<y.mean() else 'top'))
bot=[c['vel'] for c in cross if c['edge']=='bottom']; top=[c['vel'] for c in cross if c['edge']=='top']
H2ok=len(bot)==1 and len(top)==1 and bot[0]==-top[0]
herm=max(np.abs(ribbon2(0.3)[0]-ribbon2(0.3)[0].conj().T).max(),0)
out=dict(H1=H1,H1_result='PASS' if H1ok else 'FAIL',H2_crossings=cross,H2_result='PASS' if H2ok else 'FAIL',
 H3_C_no_twist=H3,H3_result='PASS' if H3ok else 'FAIL',hermiticity_check=float(herm))
print(json.dumps(out,indent=1,default=str)); json.dump(out,open('handed.json','w'),indent=1,default=str)
