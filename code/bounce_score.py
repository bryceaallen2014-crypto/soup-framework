import numpy as np, json
from bounce2 import run
def find(target,d):
    lo,hi=-1.25,-1.0
    for _ in range(60):
        mid=(lo+hi)/2; r=run(10**mid,d=d,Nmax=200); e=r['efolds']
        if e==np.inf or e>target: hi=mid
        else: lo=mid
    r=run(10**lo,d=d,Nmax=200); return lo,r
res={}; B1=True
for d in [1e-3,1e-2,1e-4]:
    for tgt in [60,70]:
        lb,r=find(tgt,d); res[f'{d}_{tgt}']=dict(log10beta=lb,**r)
        ok=r['Tend'] is not None and 2.6e12<=r['Tend']<=2.6e14
        if d==1e-3: B1&=ok
        print('d %.0e  target %d e-folds -> log10 beta %.6f, e-folds %.1f, T_end %.3e GeV (needed ~2.6e13; ratio %.1e)'%(d,tgt,lb,r['efolds'],r['Tend'],r['Tend']/2.6e13))
print('B1',B1); json.dump(dict(res=res,B1=bool(B1)),open('bounce_results.json','w'),default=float)
