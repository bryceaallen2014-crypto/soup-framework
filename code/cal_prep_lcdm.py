import numpy as np, json
from multiprocessing import Pool
from mocks_prep import theory
import cosmo
def job(a):
    h,ob,oc=a
    M=cosmo.Model('lcdm',[h,ob,oc]); return (['lcdm_f',ob,0,0,h,oc], theory(M).tolist())
if __name__=='__main__':
    jobs=[(h,ob,oc) for h in np.round(np.arange(0.664,0.7001,0.001),4) for ob in [0.0222,0.02235,0.0224,0.02245,0.0225,0.0226] for oc in np.round(np.arange(0.1190,0.12401,0.0005),5)]
    with Pool(2) as p: res=p.map(job,jobs,chunksize=50)
    np.save('cal_theory_lcdm.npy',np.array([r[1] for r in res],dtype=np.float32)); json.dump([r[0] for r in res],open('cal_keys_lcdm.json','w')); print(len(res))
