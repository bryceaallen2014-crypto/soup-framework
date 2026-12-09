import numpy as np, json
from multiprocessing import Pool
from wake3 import run
ks=np.logspace(np.log10(0.004),np.log10(0.1),60); MEs=[5,10,15,20,30,2]
def job(a):
    Me,k=a; t=run(Me,0.005,kap=k,N=3000); r=np.linalg.norm(t[-1000:],axis=1); return Me,k,r.mean(),r.std()/r.mean()
def plateaus(R):
    lk=np.log(ks); lR=np.log(R); s=np.gradient(lR,lk); f=np.abs(s)<0.15; out=[]; i=0
    while i<len(f):
        if f[i]:
            j=i
            while j<len(f) and f[j]: j+=1
            if j-i>=3: out.append(float(np.median(R[i:j])))
            i=j
        else: i+=1
    return out
if __name__=="__main__":
    with Pool(2) as p: res=p.map(job,[(m,k) for m in MEs for k in ks])
    out={}
    for m in MEs:
        R=np.array([r[2] for r in res if r[0]==m]); rd=np.array([r[3] for r in res if r[0]==m])
        pl=plateaus(R); sp=np.diff(sorted(pl)).tolist()
        ok=len(pl)>=2 and all(0.35<=x<=0.65 for x in sp)
        out[m]=dict(R=R.round(3).tolist(),round=rd.round(3).tolist(),plateaus=pl,spacings=sp,ok=ok)
        print(m,"plateaus",np.round(pl,3),"spacings",np.round(sp,3),"ok",ok,"median roundness",round(float(np.median(rd)),3))
    S1=any(out[m]['ok'] for m in [5,10,15,20,30]); S2=len(out[2]['plateaus'])==0
    print("S1",S1,"S2",S2); out['verdict']=dict(S1=S1,S2=S2)
    json.dump(out,open('wake3_results.json','w'))
