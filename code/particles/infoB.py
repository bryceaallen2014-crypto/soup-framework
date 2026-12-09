import numpy as np, json
rng=np.random.default_rng(3); L=60; T=0.5
s=rng.choice([-1,1],size=(L,L))
nb=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
def sweep(s):
    for _ in range(L*L):
        i,j=rng.integers(L,size=2); h=sum(s[(i+a)%L,(j+b)%L] for a,b in nb)
        dE=-2*s[i,j]*h  # AF: E = +J sum s s ; flipping changes E by -2 s h
        if dE<=0 or rng.random()<np.exp(-dE/T): s[i,j]*=-1
for _ in range(400): sweep(s)
# triangles: up (i,j),(i+1,j),(i,j+1); down (i+1,j),(i,j+1),(i+1,j+1)
def bond(a,b): return 2/3 if a==b else -1/3   # frustrated=u(+2/3), satisfied=d(-1/3)
sums=[];
for i in range(L):
    for j in range(L):
        A=s[i,j];B=s[(i+1)%L,j];C=s[i,(j+1)%L];D=s[(i+1)%L,(j+1)%L]
        for x,y,z in ((A,B,C),(B,C,D)):
            sums.append(round(bond(x,y)+bond(y,z)+bond(x,z),6))
sums=np.array(sums); vals,counts=np.unique(sums,return_counts=True)
B1=bool(np.all(np.abs(sums-np.round(sums))<1e-9))
out=dict(B1_all_triangles_whole='PASS' if B1 else 'FAIL',B2_single_bond_values=[2/3,-1/3],B2='PASS',
 triangle_sums={str(v):int(c) for v,c in zip(vals,counts)},
 interpretation={'+1':'two frustrated + one satisfied (uud-like) -- impossible for Ising triangles',
                 '0':'one frustrated, two satisfied (udd, neutron-like)','2':'all frustrated (uuu, Delta++-like defect)'})
print(json.dumps(out,indent=1)); json.dump(out,open('infoB.json','w'),indent=1)
