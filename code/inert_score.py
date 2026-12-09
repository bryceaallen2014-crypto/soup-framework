import numpy as np, json
from multiprocessing import Pool
from inert import run
Rg={0.08:0.439,0.12:0.317}; R0s=[0.3,0.6,0.9,1.2,1.5,1.8,2.1,2.4]
def job(a):
    w,C,R0=a; X=run(w,C,R0,N=8000); return w,C,R0,float(np.linalg.norm(X[-500:],axis=1).mean())
if __name__=="__main__":
    with Pool(2) as p: res=p.map(job,[(w,C,R0) for w in Rg for C in [-3e-4,3e-4] for R0 in R0s])
    for r in res: print(r)
    I1=all(sum(abs(Rf-Rg[w])<=0.05 for ww,C,R0,Rf in res if ww==w and C<0)>=7 for w in Rg)
    I2=all(Rf>1.3*R0 for w,C,R0,Rf in res if C>0 and R0>=0.9)
    print('I1',I1,'I2',I2,'PASS',I1 and I2); json.dump(dict(runs=res,I1=I1,I2=I2),open('inert_results.json','w'))
