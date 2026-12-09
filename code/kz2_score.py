import numpy as np, json
from multiprocessing import Pool
from tdgl import run
def job(a):
    tau,seed=a; m,_=run(B0=0.0,tauQ=tau,seed=seed,noise=1e-4,T0=1.2,T1=0.6,halfcount=True); return tau,seed,m
if __name__=="__main__":
    with Pool(2) as p: R=p.map(job,[(t,s) for t in [100,400,1600] for s in [0,1]])
    for r in R: print(r)
    nv={t:np.mean([m['nv'] for tt,s,m in R if tt==t]) for t in [100,400,1600]}
    K1=nv[100]>nv[400]>nv[1600]; ts=np.array([100,400,1600.]); y=np.array([nv[t] for t in ts])
    p_=-np.polyfit(np.log(ts),np.log(np.maximum(y,1e-9)),1)[0]; K2=0.25<=p_<=0.75; K3=all(m['T']<1.0 for _,_,m in R)
    print('mean nv',nv,'exponent %.3f'%p_,'K1',K1,'K2',K2,'K3',K3,'PASS',K1 and K2 and K3)
    json.dump(dict(runs=R,nv=nv,p=p_,K=[bool(K1),bool(K2),bool(K3)]),open('kz2_results.json','w'),default=float)
