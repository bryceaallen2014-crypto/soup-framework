import numpy as np, json
rng=np.random.default_rng(11); L=48
# vertices: A(i,j)=2*(i*L+j), B(i,j)=2*(i*L+j)+1 ; A(i,j) bonds: t0->B(i,j), t1->B(i-1,j), t2->B(i,j-1)
def A(i,j): return 2*((i%L)*L+(j%L))
def B(i,j): return 2*((i%L)*L+(j%L))+1
nbrA=[[B(i,j),B(i-1,j),B(i,j-1)] for i in range(L) for j in range(L)]
nbrB=[[A(i,j),A(i+1,j),A(i,j+1)] for i in range(L) for j in range(L)]
def nbrs(v): return nbrA[v//2] if v%2==0 else nbrB[v//2]
mate=np.zeros(2*L*L,int)
for i in range(L):
    for j in range(L): mate[A(i,j)]=B(i,j); mate[B(i,j)]=A(i,j)   # all type-0: valid covering
hist=np.zeros((L,L))
def worm(record=True):
    v0=2*rng.integers(L*L); h=mate[v0]; mate[v0]=-1; mate[h]=-1; steps=0
    i0,j0=divmod(v0//2,L)
    while True:
        if record:
            ih,jh=divmod(h//2,L); hist[(ih-i0)%L,(jh-j0)%L]+=1
        a=nbrs(h)[rng.integers(3)]
        if a==v0: mate[a]=h; mate[h]=a; return steps
        b2=mate[a]; mate[a]=h; mate[h]=a; mate[b2]=-1; h=b2; steps+=1
for _ in range(20000): worm(False)
nmeas=4000; corr=np.zeros(L); n0=0.0
type0=lambda i,j: mate[A(i,j)]==B(i,j)
acc=np.zeros(L); cnt=0
for m in range(nmeas):
    for _ in range(50): worm(True)
    occ=np.array([[mate[A(i,j)]==B(i,j) for j in range(L)] for i in range(L)],float)
    n0+=occ.mean()
    # correlation along i (same j) for type-0 bonds
    for r in range(L): acc[r]+=(occ*np.roll(occ,-r,axis=0)).mean()
    cnt+=1
rho=n0/cnt; C=acc/cnt-rho**2
rs=np.array([3,6,9,12,15,18]); Cv=np.abs(C[rs]); p=-np.polyfit(np.log(rs),np.log(Cv),1)[0]
# monomer correlation along i at j=0 offset, A->B head displacement; use radial-ish: along (i,0)
G=hist[:,0]/hist.sum(); rm=np.array([3,6,9,12,15,18]); q=-np.polyfit(np.log(rm),np.log(G[rm]),1)[0]
out=dict(rho_type0=rho,C_at=dict(zip(map(int,rs),map(float,C[rs]))),p=p,L1='PASS' if abs(p-2)<=0.2 else 'FAIL',
 G_at=dict(zip(map(int,rm),map(float,G[rm]))),q=q,L2='PASS' if abs(q-0.5)<=0.1 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('light.json','w'),indent=1)
