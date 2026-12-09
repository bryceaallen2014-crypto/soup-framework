import numpy as np, json, sys
from multiprocessing import Pool
from mocks_prep import theory
import membrane, cosmo
OB=0.0224
def job(a):
    kind,p1,p2,p3,h,oc=a
    try:
        if kind=='lcdm': M=cosmo.Model('lcdm',[h,OB,oc])
        elif kind=='pipe': M=cosmo.Model('pipe',[h,OB,oc,p1,p2])
        else: M=membrane.Mem([h,OB,oc,p1,p2,p3],'mem')
        return (list(a), theory(M).tolist() if M.ok else None)
    except Exception: return (list(a),None)
if __name__=='__main__':
    hs=np.round(np.arange(0.664,0.7001,0.004),4); ocs=[0.1195,0.1205,0.1215,0.1225,0.1235]
    jobs=[('lcdm',0,0,0,h,oc) for h in hs for oc in ocs]
    jobs+=[('pipe',t,z,0,h,oc) for t in [1.0,1.5,2.0,2.5,3.0,4.0] for z in [0.3,0.45,0.6,0.75,0.9,1.2] for h in hs for oc in ocs]
    jobs+=[('mem',k,n,tau,h,oc) for k in [1,2,3.2,5,8] for n in [0,0.25,0.5,0.75,1.0] for tau in [0,1.0,1.5,1.9,2.5,3.5] for h in hs for oc in ocs]
    print(len(jobs),flush=True)
    with Pool(2) as p: res=p.map(job,jobs,chunksize=20)
    L=13+3+len(cosmo.sn_z)
    np.save('cal_theory.npy',np.array([r[1] if r[1] else [np.nan]*L for r in res],dtype=np.float32))
    json.dump([r[0] for r in res],open('cal_keys.json','w'))
    print(len(res),sum(r[1] is None for r in res),flush=True)
