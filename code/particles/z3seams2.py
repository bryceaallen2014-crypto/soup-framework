import numpy as np, json
rng=np.random.default_rng(1)
# triangular lattice in axial coords (i,j); neighbours (+-1,0),(0,+-1),(+1,-1),(-1,+1); position x=i+j/2, y=j*sqrt3/2
NB=[(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]
def energy(q,mask):
    E=0
    for di,dj in NB[::2]:
        s=np.roll(np.roll(q,-di,0),-dj,1); m=mask&np.roll(np.roll(mask,-di,0),-dj,1)
        E+=np.sum((q!=s)&m)
    return E
def anneal(q,free,mask,Ts):
    sub=[(np.add.outer(np.arange(q.shape[0]),np.arange(q.shape[1]))%3==k) for k in range(3)]  # (i+j)? use (i - j) mod 3 colouring
    sub=[((np.subtract.outer(np.arange(q.shape[0]),np.arange(q.shape[1])))%3==k) for k in range(3)]
    for T in Ts:
        for s in sub:
            sel=s&free
            new=(q+rng.integers(1,3,q.shape))%3
            dE=np.zeros(q.shape)
            for di,dj in NB:
                nq=np.roll(np.roll(q,-di,0),-dj,1); nm=np.roll(np.roll(mask,-di,0),-dj,1)
                dE+=((new!=nq)&nm).astype(float)-((q!=nq)&nm).astype(float)
            acc=sel&((dE<=0)|(rng.random(q.shape)<np.exp(-np.clip(dE,0,50)/max(T,1e-9))))
            q=np.where(acc,new,q)
    return q
Ts=list(np.geomspace(0.8,0.05,600))+[0.01]*200
# Q1 strip: width W=60, height H, periodic in j? use non-periodic box with fixed columns
q1=[]
for H in (20,40,60,80):
    W=60; q=np.zeros((W,H),int); q[W//2+rng.integers(-6,7,size=H)[None,:]>np.arange(W)[:,None]]=0; q[np.arange(W)[:,None]>=W//2+rng.integers(-6,7,size=H)[None,:]]=1; mask=np.ones((W,H),bool)
    free=np.ones((W,H),bool); free[0,:]=False; free[-1,:]=False; q[0,:]=0; q[-1,:]=1
    # remove wrap bonds by padding: mask row boundaries
    pad=np.zeros((W+2,H+2),bool); pad[1:-1,1:-1]=True; Q=np.zeros((W+2,H+2),int); Q[1:-1,1:-1]=q; F=np.zeros_like(pad); F[1:-1,1:-1]=free
    Q=anneal(Q,F,pad,Ts); q1.append((H,int(energy(Q,pad))))
Hs=np.array([h for h,_ in q1]); Es=np.array([e for _,e in q1])
A=np.vstack([Hs,np.ones_like(Hs)]).T; coef,res,_,_=np.linalg.lstsq(A,Es,rcond=None)
pred=A@coef; R2=1-np.sum((Es-pred)**2)/np.sum((Es-Es.mean())**2)
# Q2 disk
R=45; n=2*R+10; I,J=np.meshgrid(np.arange(n)-n//2,np.arange(n)-n//2,indexing='ij')
X=I+J/2; Y=J*np.sqrt(3)/2; r=np.hypot(X,Y); ang=(np.degrees(np.arctan2(Y,X))+360)%360
inside=r<=R; rim=(r>R-1.5)&inside
bounds=[0,100,220,360]
qb=np.where(ang<100,0,np.where(ang<220,1,2))
sx,sy=10.0,-6.0; a2=(np.degrees(np.arctan2(Y-sy,X-sx))+360)%360
q=np.where(a2<100,0,np.where(a2<220,1,2)); q[rim]=qb[rim]; free=inside&~rim
q=anneal(q,free,inside,Ts)
# junction: interior site whose 2-ring contains all three states; take centroid
alls=np.zeros_like(inside)
for di in range(-2,3):
    for dj in range(-2,3):
        pass
cnt=[np.zeros(q.shape,bool) for _ in range(3)]
for di in range(-2,3):
    for dj in range(-2,3):
        s=np.roll(np.roll(q,-di,0),-dj,1)
        for k in range(3): cnt[k]|=(s==k)
jmask=cnt[0]&cnt[1]&cnt[2]&free&(r<R-8)
jx,jy=X[jmask].mean(),Y[jmask].mean()
# seam directions: for each pair (a,b), seam sites = free sites with a neighbour pair a/b; fit direction from junction
angles={}
for a,b in ((0,1),(1,2),(2,0)):
    m=np.zeros(q.shape,bool)
    for di,dj in NB:
        s=np.roll(np.roll(q,-di,0),-dj,1); m|=((q==a)&(s==b))
    m&=free&(np.hypot(X-jx,Y-jy)>6)&(np.hypot(X-jx,Y-jy)<R-6)
    vx,vy=(X[m]-jx).mean(),(Y[m]-jy).mean(); angles[f'{a}{b}']=float(np.degrees(np.arctan2(vy,vx))%360)
dirs=sorted(angles.values()); gaps=[(dirs[1]-dirs[0]),(dirs[2]-dirs[1]),(360-dirs[2]+dirs[0])]
R_=dict(Q1=dict(rows=q1,sigma=float(coef[0]),R2=float(R2),verdict='PASS' if R2>0.99 and coef[0]>0 else 'FAIL'),
        Q2=dict(junction=[float(jx),float(jy)],n_junction_sites=int(jmask.sum()),seam_dirs=angles,angles=gaps,
                verdict='PASS' if all(abs(g-120)<=12 for g in gaps) else 'FAIL'))
json.dump(R_,open('z3seams2.json','w'),indent=1); print(json.dumps(R_,indent=1))
np.save('z3_disk2.npy',q)
