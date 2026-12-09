import numpy as np, json
from multiprocessing import Pool
from mocks_prep import theory
import membrane, cosmo
OB,OC=0.02248,0.12010
def job(a):
    kind,k,n,tau,h=a
    try:
        M=cosmo.Model('lcdm',[h,OB,OC]) if kind=='lcdm' else membrane.Mem([h,OB,OC,k,n,tau],'mem')
        return (a, theory(M).tolist() if M.ok else None)
    except Exception: return (a,None)
if __name__=='__main__':
    hs=np.round(np.arange(0.664,0.7001,0.003),4)
    jobs=[('lcdm',0,0,0,h) for h in hs]
    for k in [0.5,1,2,3.2,5,8]:
        for n in [0,0.25,0.5,0.75,1.0,1.5]:
            for tau in [0,0.75,1.5,1.9,2.5,3.5]:
                for h in hs: jobs.append(('mem',k,n,tau,h))
    with Pool(4) as p: res=p.map(job,jobs,chunksize=16)
    L=13+3+len(cosmo.sn_z)
    np.save('mem_theory.npy',np.array([r[1] if r[1] else [np.nan]*L for r in res]))
    json.dump([list(r[0]) for r in res],open('mem_keys.json','w'))
    print(len(res),sum(r[1] is None for r in res))
