import numpy as np, json
from multiprocessing import Pool
from tdgl import run
def job(a):
    B0,tau,seed=a; res,_=run(B0=B0,tauQ=tau,seed=seed,noise=1e-4,checks=(1.2,0.5,0.1)); return B0,tau,seed,res
if __name__=="__main__":
    jobs=[(0.0,200,0),(0.0,200,1),(0.0,1600,0),(0.0,1600,1),(0.02,200,0),(0.02,1600,0),(0.02,1600,1)]
    with Pool(2) as p: R=p.map(job,jobs)
    for B0,tau,s,res in R: print('B0',B0,'tau',tau,'seed',s,{T:{k:round(v,4) if isinstance(v,float) else v for k,v in m.items()} for T,m in res.items()})
    M1=all(res[1.2]['psi']<0.1 for _,_,_,res in R)
    M2=all(res[0.1]['Bin']/0.02<0.2 for B0,tau,_,res in R if B0>0 and tau==1600)
    f=np.mean([res[0.5]['nv'] for B0,tau,_,res in R if B0==0 and tau==200]); sl=np.mean([res[0.5]['nv'] for B0,tau,_,res in R if B0==0 and tau==1600])
    M3=sl>0 and f/sl>=1.5 or (sl==0 and f>0)
    M4=all(abs(res[0.1]['net']-res[0.1]['flux_in']/(2*np.pi))<=max(1,0.2*abs(res[0.1]['flux_in']/(2*np.pi))) for B0,_,_,res in R if B0>0)
    print('KZ fast %.1f slow %.1f'%(f,sl)); print('M1',M1,'M2',M2,'M3',M3,'M4',M4,'PASS',M1 and M2 and M3 and M4)
    json.dump(dict(runs=[(a,b,c,{str(k):v for k,v in d.items()}) for a,b,c,d in R],M=[bool(M1),bool(M2),bool(M3),bool(M4)]),open('meissner_results.json','w'))
