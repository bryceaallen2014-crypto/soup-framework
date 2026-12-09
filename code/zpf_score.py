import numpy as np, json
from multiprocessing import Pool
from field import Sea, run
from zpf import fill
def job(a):
    g,R0,seed=a; sea=Sea(N=128,sponge=0,dt=0.1); sea.damp[:]=0
    if seed: fill(sea,seed)
    out,_=run(0.05,float(R0),g=g,T=6000,sea=sea); t,R=out[:,0],out[:,5]; return g,R0,seed,float((R[t>=3000]**2).mean()),R[::10].round(3).tolist()
if __name__=="__main__":
    jobs=[(g,R0,s) for g in [0.3,0.6] for R0 in [2,5,8] for s in [1,2]]+[(0.3,5,0)]
    with Pool(2) as p: res=p.map(job,jobs)
    for r in res: print(r[:4])
    m=[r for r in res if r[2]]; ctl=[r for r in res if not r[2]][0]
    Z0=ctl[3]<5; gm=np.mean([r[3] for r in m]); Z1=15<=gm<=25
    g3=np.mean([r[3] for r in m if r[0]==0.3]); g6=np.mean([r[3] for r in m if r[0]==0.6]); Z2=0.75<=g6/g3<=1.33
    sm=[np.mean([r[3] for r in m if r[1]==R0]) for R0 in [2,5,8]]; Z3=max(sm)/min(sm)<=1.33
    print('control',round(ctl[3],2),'grand',round(gm,2),'g0.3',round(g3,2),'g0.6',round(g6,2),'starts',np.round(sm,2))
    print('Z0',Z0,'Z1',Z1,'Z2',Z2,'Z3',Z3,'PASS',Z0 and Z1 and Z2 and Z3)
    json.dump(dict(runs=res,grand=gm,g3=g3,g6=g6,starts=sm,ctl=ctl[3],Z=[bool(Z0),bool(Z1),bool(Z2),bool(Z3)]),open('zpf_results.json','w'))
