import numpy as np, json
from multiprocessing import Pool
from wake7 import run
from orbit_theory_db import bands
ks=np.logspace(np.log10(0.004),np.log10(0.08),50); CS=[0.008,0.012]
B={(m,c):bands(np.load(f'th_{m}_{c}.npy')) for m in ['FIX','DB'] for c in CS}
def pred(m,c,k):
    out=[]
    for i,b in enumerate(B[(m,c)]):
        R,u,kk=b.T
        if kk.min()<=k<=kk.max(): out.append((i,float(np.interp(k,kk[::-1],R[::-1]))))
    return out
def hit(m,c,k,R):
    p=pred(m,c,k)
    if not p: return None
    d,i=min((abs(R-r),i) for i,r in p); return i if d<=0.05 else None
def job(a):
    m,c,k=a; X,U=run(m,10,c,k,seed=4); return m,c,k,float(np.linalg.norm(X[-1000:],axis=1).mean()),float(U[-1000:].mean())
if __name__=="__main__":
    with Pool(2) as p: res=p.map(job,[(m,c,k) for m in ['FIX','DB'] for c in CS for k in ks])
    out={'runs':res}; H={}
    for m in ['FIX','DB']:
        for c in CS:
            rr=[r for r in res if r[0]==m and r[1]==c]
            for th in ['FIX','DB']: H[(m,c,th)]=np.mean([hit(th,c,k,R) is not None for _,_,k,R,u in rr])
            print(m,c,'hit vs FIX',round(H[(m,c,'FIX')],3),'vs DB',round(H[(m,c,'DB')],3))
    G1=all(H[('DB',c,'DB')]>=0.6 for c in CS); G2=all(H[('DB',c,'DB')]>=1.5*H[('DB',c,'FIX')] for c in CS)
    G3=all(H[('FIX',c,'FIX')]>=1.5*H[('FIX',c,'DB')] for c in CS)
    rung={}
    for _,c,k,R,u in [r for r in res if r[0]=='DB']:
        i=hit('DB',c,k,R)
        if i is not None: rung.setdefault((c,i),[]).append((R,u*R))
    common=sorted(set(i for c,i in rung if c==0.008)&set(i for c,i in rung if c==0.012)); g4=[]
    for i in common:
        a=np.array(rung[(0.008,i)]); b=np.array(rung[(0.012,i)]); Lr=b[:,1].mean()/a[:,1].mean(); Rr=b[:,0].mean()/a[:,0].mean()
        g4.append(dict(rung=i,L_ratio=Lr,R_ratio=Rr,n=(len(a),len(b)))); print('rung',i,'L ratio',round(Lr,3),'R ratio',round(Rr,3),'n',len(a),len(b))
    G4=len(g4)>=2 and all(0.92<=g['L_ratio']<=1.08 and g['R_ratio']<=0.90 for g in g4)
    print('G1',G1,'G2',G2,'G3',G3,'G4',G4,'PASS',G1 and G2 and G3 and G4)
    out.update(H={str(k):v for k,v in H.items()},g4=g4,verdict=dict(G1=G1,G2=G2,G3=G3,G4=bool(G4)))
    json.dump(out,open('dbs_results.json','w'),default=float)
