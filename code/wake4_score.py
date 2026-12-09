import numpy as np, json
from multiprocessing import Pool
from wake3 import run
ks=np.logspace(np.log10(0.0045),np.log10(0.09),80); MEs=[10,15,2]; L=np.array([0.44,0.93,1.45,1.95])
def job(a):
    Me,k=a; t=run(Me,0.005,kap=k,N=3000,seed=1); return Me,float(np.linalg.norm(t[-1000:],axis=1).mean())
if __name__=="__main__":
    with Pool(2) as p: res=p.map(job,[(m,k) for m in MEs for k in ks])
    out={}
    for m in MEs:
        R=np.array([r[1] for r in res if r[0]==m]); f=float(np.mean(np.min(np.abs(R[:,None]-L),1)<=0.08))
        out[m]=dict(R=R.round(3).tolist(),f=f); print(m,"f",round(f,3))
    O1=out[10]['f']>=0.65 and out[15]['f']>=0.65; O2=out[2]['f']<=0.45
    print("O1",O1,"O2",O2); out['verdict']=dict(O1=O1,O2=O2); json.dump(out,open('wake4_results.json','w'))
