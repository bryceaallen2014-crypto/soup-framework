"""v237: photon spectrum of uniform ring exchange (combinatorial curl-curl) on a random periodic Delaunay graph. See ringex_predeclared.md"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, json, sys, time
from scipy.spatial import Delaunay
def graph(N, seed):
    rng=np.random.default_rng(seed); P=rng.random((N,3))
    offs=np.array([[i,j,k] for i in (-1,0,1) for j in (-1,0,1) for k in (-1,0,1)],float)
    X=np.vstack([P+o for o in offs]); T=Delaunay(X).simplices
    T=T[np.all((X[T].mean(1)>=0)&(X[T].mean(1)<1),1)]%N
    E=np.unique(np.sort(np.vstack([T[:,[a,b]] for a,b in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))]),1),axis=0)
    F=np.unique(np.sort(np.vstack([T[:,[a,b,c]] for a,b,c in ((0,1,2),(0,1,3),(0,2,3),(1,2,3))]),1),axis=0)
    eid={(u,v):i for i,(u,v) in enumerate(E)}
    r,c,d=[],[],[]
    for fi,(a,b,cc) in enumerate(F):        # boundary a->b->c->a, edges oriented low->high
        for (u,v),s in (((a,b),1),((b,cc),1),((a,cc),-1)):
            r.append(fi); c.append(eid[(u,v)]); d.append(s)
    C=sp.csr_matrix((d,(r,c)),shape=(len(F),len(E)))
    D=sp.csr_matrix((np.tile([-1.,1.],len(E)),(np.repeat(np.arange(len(E)),2),E.ravel())),shape=(len(E),N))
    return P,E,F,C,D
def run(N,seed=237):
    t0=time.time(); P,E,F,C,D=graph(N,seed)
    q1=int(np.abs((C@D).toarray() if N<0 else (C@D).data).max()) if (C@D).nnz else 0
    CC=(C.T@C).tocsc(); L=(D@D.T).tocsc()
    # scale: estimate largest photon scale by the curl-curl diagonal; mu large so gradient branch sits far above the window
    mu=50.0
    A=(CC+mu*L).tocsc()
    w,V=sla.eigsh(A,k=70,sigma=-1e-3,which='LM')
    o=np.argsort(w); w,V=w[o],V[:,o]
    trans=np.linalg.norm(D.T@V,axis=0)/np.linalg.norm(V,axis=0)
    keep=(w>1e-6*w.max())
    lam=w[keep]; tr=trans[keep]
    om=np.sqrt(lam); g=np.diff(om)/om[:-1]
    # clusters: expected sizes 12,24,16 -> split at the largest relative gaps near those positions
    def cl(a,b): x=om[a:b]; return dict(n=b-a,mean=float(x.mean()),relspread=float(x.std()/x.mean()))
    s1,s2,s3=cl(0,12),cl(12,36),cl(36,min(52,len(om)))
    res=dict(N=N,edges=len(E),faces=len(F),Q1_CD_max=q1,n_zero_harmonic=int((~keep).sum()),
             max_transverse_violation=float(tr.max()),omega=[float(x) for x in om[:56]],
             gap_after_12=float(g[11]),gap_after_36=float(g[35]) if len(g)>35 else None,
             largest_gaps_at=[int(i)+1 for i in np.argsort(g[:54])[::-1][:4]],
             shell1=s1,shell2=s2,shell3=s3,ratio21=s2["mean"]/s1["mean"],ratio31=s3["mean"]/s1["mean"],
             speed_per_spacing=float(s1["mean"]/(2*np.pi)*N**(1/3)),seconds=time.time()-t0)
    return res
if __name__=="__main__":
    out={str(n):run(int(n)) for n in sys.argv[1:]}
    print(json.dumps({k:{kk:vv for kk,vv in v.items() if kk!="omega"} for k,v in out.items()},indent=1))
    json.dump(out,open("ringex_%s.json"%"_".join(sys.argv[1:]),"w"),indent=1)
