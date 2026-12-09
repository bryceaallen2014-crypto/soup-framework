import numpy as np, json
from multiprocessing import Pool
from dilate import run
R0s=[0.3,0.6,0.9,1.2,1.5]
def job(a):
    C,R0=a; X=run(0.08,C,R0,10,6000); return C,R0,float(np.linalg.norm(X[-300:],axis=1).mean())
if __name__=="__main__":
    with Pool(2) as p: res=p.map(job,[(C,R0) for C in [-3e-4,3e-4] for R0 in R0s])
    for r in res: print(r)
    D1=all(abs(Rf-0.439)>0.05 and Rf>1.3*R0 for C,R0,Rf in res if C<0); D2=all(Rf<0.5*R0 for C,R0,Rf in res if C>0)
    print('D1',D1,'D2',D2,'PASS',D1 and D2); json.dump(dict(runs=res,D1=D1,D2=D2),open('dilate_results.json','w'))
