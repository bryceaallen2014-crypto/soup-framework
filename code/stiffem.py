import numpy as np, json, sys
src=open('kind.py').read().split('res={}')[0]
src=src.replace('W=np.zeros((3,3))','W=np.zeros((4,4))').replace('for R in (1,2):','for R in (1,2,3):').replace('for Tt in (1,2):','for Tt in (1,2,3):')
exec(src)
def runU1(beta,gaps,start,therm=200,meas=240):
    B=betamap(beta,gaps)
    T=np.zeros((D,)+shape) if start=='cold' else rng.uniform(-np.pi,np.pi,(D,)+shape)
    for _ in range(therm): u1_sweep(T,B,delta=0.5)
    acc=np.zeros((4,4)); k=0
    for t in range(meas):
        u1_sweep(T,B,delta=0.5)
        if t%3==0: acc+=loops_u1(T); k+=1
    W=acc/k
    c=lambda R:(lambda v: float(-np.log(v)) if v>0 else None)(W[R,R]*W[R-1,R-1]/(W[R,R-1]*W[R-1,R]))
    return dict(chi22=c(2),chi33=c(3),plaq=float(W[1,1]))
res={}
for f in (0,0.02,0.05,0.10,0.20,0.30):
    g=np.random.default_rng(77).random(shape)<f; gaps=[tuple(x) for x in np.argwhere(g)]
    res[f]={s:runU1(8.37,gaps,s) for s in ('cold','hot')}; print(f,res[f],file=sys.stderr)
locked=lambda r: any((v['chi33'] is None) or v['chi33']>0.02 for v in r.values())
E1=not locked(res[0.02]); E2=all(not locked(res[f]) for f in res if f<=0.10)
lock_f=[f for f in sorted(res) if locked(res[f])]
out=dict(scan=res,E1='PASS' if E1 else 'FAIL',E2='PASS' if E2 else 'FAIL',E3_lowest_lock_f=lock_f[0] if lock_f else None)
print(json.dumps(out,indent=1)); json.dump(out,open('stiffem.json','w'),indent=1)
