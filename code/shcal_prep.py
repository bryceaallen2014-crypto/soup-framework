import numpy as np, json
from multiprocessing import Pool
from mocks_prep import theory
import shadow, cosmo
OB=0.0224
def job(a):
    k,m,tau,h,oc=a
    try:
        M=shadow.Shadow([h,OB,oc,k,m,tau]); return (['shadow',k,m,tau,h,oc], theory(M).tolist() if M.ok else None)
    except Exception: return (['shadow',k,m,tau,h,oc],None)
if __name__=='__main__':
    hs=np.round(np.arange(0.664,0.7001,0.004),4); ocs=[0.1195,0.1205,0.1215,0.1225,0.1235]
    jobs=[(k,m,t,h,oc) for k in [3,5,7,10,14] for m in [0.5,1.0,1.5] for t in [2,3,4,6] for h in hs for oc in ocs]
    with Pool(2) as p: res=p.map(job,jobs,chunksize=20)
    L=13+3+len(cosmo.sn_z)
    np.save('shcal_theory.npy',np.array([r[1] if r[1] else [np.nan]*L for r in res],dtype=np.float32)); json.dump([r[0] for r in res],open('shcal_keys.json','w'))
    print(len(res),sum(r[1] is None for r in res))
