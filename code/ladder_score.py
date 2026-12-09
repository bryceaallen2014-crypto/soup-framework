import numpy as np, json
from multiprocessing import Pool
from wake3 import run
ks=np.logspace(np.log10(0.005),np.log10(0.085),70)
def bands(Me):
    t=np.load(f'orbit_theory_Me{Me}.npy'); R,u,k=t.T; ok=(np.gradient(k,R)<0)&(k>0); out=[];i=0
    while i<len(R):
        if ok[i]:
            j=i
            while j<len(R) and ok[j]: j+=1
            out.append((R[i:j],k[i:j])); i=j
        else: i+=1
    return out
def predicted(Me,kap):
    res=[]
    for bi,(R,k) in enumerate(bands(Me)):
        if k.min()<=kap<=k.max(): res.append((bi,float(np.interp(kap,k[::-1],R[::-1]))))
    return res
def job(a):
    Me,k=a; t=run(Me,0.005,kap=k,N=3000,seed=2); return Me,float(np.linalg.norm(t[-1000:],axis=1).mean())
def score(Rsim,Me):
    hits=[];bs=set()
    for k,R in zip(ks,Rsim):
        p=predicted(Me,k); d=[(abs(R-r),b) for b,r in p]
        if d and min(d)[0]<=0.05: hits.append(1); bs.add(min(d)[1])
        else: hits.append(0)
    return float(np.mean(hits)),sorted(bs)
if __name__=="__main__":
    with Pool(2) as p: res=p.map(job,[(m,k) for m in [10,15,2] for k in ks])
    Rs={m:[r[1] for r in res if r[0]==m] for m in [10,15,2]}; out={'R':Rs}; allpass=True
    for Me in [10,15]:
        f,b=score(Rs[Me],Me); fc,_=score(Rs[2],Me)
        H1=f>=0.6; H2=f>=2*fc; H3=len(b)>=3; allpass&=H1 and H2 and H3
        out[Me]=dict(hit=f,control=fc,bands=b,H1=H1,H2=H2,H3=H3)
        print(Me,"hit",round(f,3),"control",round(fc,3),"bands",b,H1,H2,H3)
    print("PASS",allpass); out['PASS']=allpass; json.dump(out,open('ladder_results.json','w'))
