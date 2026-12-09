import numpy as np, json
from kgwake import run
from kg_theory import bands
ks=np.logspace(np.log10(0.004),np.log10(0.15),50); CS=[0.0045,0.008]
B={c:bands(np.load(f'kgth_{c}.npy')) for c in CS}
def hit(c,k,R):
    best=None
    for i,b in enumerate(B[c]):
        RR,u,kk=b.T
        if kk.min()<=k<=kk.max():
            r=np.interp(k,kk[np.argsort(kk)],RR[np.argsort(kk)]); d=abs(R-r)
            if best is None or d<best[0]: best=(d,i)
    return best[1] if best and best[0]<=0.05 else None
runs=[]
for c in CS:
    for k in ks:
        X=run(10,c,kap=k,N=3000,seed=5); R=float(np.linalg.norm(X[-1000:],axis=1).mean()); u=float(np.linalg.norm(np.diff(X[-1001:],axis=0),axis=1).mean())
        runs.append((c,float(k),R,u))
H={}
for c in CS:
    o=[x for x in CS if x!=c][0]; rr=[r for r in runs if r[0]==c]
    H[c]=(np.mean([hit(c,k,R) is not None for _,k,R,u in rr]),np.mean([hit(o,k,R) is not None for _,k,R,u in rr]))
    print('C',c,'hit own',round(H[c][0],3),'hit other',round(H[c][1],3))
K1=all(H[c][0]>=0.6 for c in CS); K2=all(H[c][0]>=1.5*H[c][1] for c in CS)
sel={c:[(R,u*R) for cc,k,R,u in runs if cc==c and hit(c,k,R) is not None and 0.08<=u*R<=0.20] for c in CS}
print('K3 counts',{c:len(v) for c,v in sel.items()})
if all(len(v)>=2 for v in sel.values()):
    a=np.array(sel[0.0045]); b=np.array(sel[0.008]); Lr=b[:,1].mean()/a[:,1].mean(); Rr=b[:,0].mean()/a[:,0].mean()
    K3=0.92<=Lr<=1.08 and Rr<=0.85; print('L ratio',round(Lr,3),'R ratio',round(Rr,3))
else: K3=False; Lr=Rr=None
print('K1',K1,'K2',K2,'K3',K3,'PASS',K1 and K2 and K3)
json.dump(dict(runs=runs,H={str(k):v for k,v in H.items()},Lr=Lr,Rr=Rr,verdict=dict(K1=bool(K1),K2=bool(K2),K3=bool(K3))),open('kg_results.json','w'),default=float)
