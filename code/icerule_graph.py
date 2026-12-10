"""v236: build the periodic Delaunay grain graph and write it for the C worm (see icerule_predeclared.md)."""
import numpy as np, sys
from scipy.spatial import Delaunay
N=int(sys.argv[1]); rng=np.random.default_rng(236)
P=rng.random((N,3))
offs=np.array([[i,j,k] for i in (-1,0,1) for j in (-1,0,1) for k in (-1,0,1)],float)
X=np.vstack([P+o for o in offs]); T=Delaunay(X).simplices
cen=X[T].mean(1); T=T[np.all((cen>=0)&(cen<1),1)]
pairs=set()
for a,b in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)):
    for u,v in zip(T[:,a]%N,T[:,b]%N):
        if u!=v: pairs.add((min(u,v),max(u,v)))
E=np.array(sorted(pairs),dtype=np.int32)
d=P[E[:,1]]-P[E[:,0]]; d-=np.round(d)                 # minimum-image link vector u->v
mid=P[E[:,0]]+d/2
deg=np.bincount(E.ravel(),minlength=N)
print("N",N,"edges",len(E),"mean degree",deg.mean(),"odd-degree fraction",(deg%2==1).mean())
np.save("ice_points.npy",P); np.save("ice_deg.npy",deg)
with open("ice_graph.bin","wb") as f:
    np.array([N,len(E)],np.int32).tofile(f); E.tofile(f); d.astype(np.float64).tofile(f); mid.astype(np.float64).tofile(f); P.astype(np.float64).tofile(f)
