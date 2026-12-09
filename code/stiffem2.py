import numpy as np, json, sys
exec(open('stiffem.py').read().split('res={}\nfor f')[0])
def staples(T,B,mu):
    Sr=np.zeros(shape); Si=np.zeros(shape)
    for nu in range(D):
        if nu==mu: continue
        bp=B[tuple(sorted((mu,nu)))]
        af=sh(T[nu],mu,1)-sh(T[mu],nu,1)-T[nu]
        ab=sh(T[nu],nu,-1)-sh(sh(T[nu],mu,1),nu,-1)-sh(T[mu],nu,-1)
        bb=sh(bp,nu,-1)
        Sr+=bp*np.cos(af)+bb*np.cos(ab); Si+=bp*np.sin(af)+bb*np.sin(ab)
    return Sr,Si
def overrelax(T,B):
    for mu in range(D):
        for par in (0,1):
            Sr,Si=staples(T,B,mu); phi=np.arctan2(Si,Sr)
            new=-2*phi-T[mu]
            ok=(X==par)&((Sr**2+Si**2)>1e-12)
            T[mu]=np.where(ok,(new+np.pi)%(2*np.pi)-np.pi,T[mu])
def step(T,B):
    u1_sweep(T,B,delta=0.5)
    for _ in range(4): overrelax(T,B)
def run2(beta,gaps,start):
    Bf=betamap(beta,gaps)
    if start=='cold':
        T=np.zeros((D,)+shape)
        for _ in range(1800): step(T,Bf)
    else:
        T=rng.uniform(-np.pi,np.pi,(D,)+shape)
        for i in range(1500):
            b=1.5+(beta-1.5)*i/1499
            if i%50==0: Bcur=betamap(b,gaps)
            step(T,Bcur)
        for _ in range(300): step(T,Bf)
    acc=np.zeros((4,4)); k=0
    for t in range(240):
        step(T,Bf)
        if t%3==0: acc+=loops_u1(T); k+=1
    W=acc/k
    c=lambda R:(lambda v: float(-np.log(v)) if v>0 else None)(W[R,R]*W[R-1,R-1]/(W[R,R-1]*W[R-1,R]))
    return dict(chi22=c(2),chi33=c(3),plaq=float(W[1,1]))
res={}
for f in (0,0.02,0.05,0.10,0.20):
    g=np.random.default_rng(77).random(shape)<f; gaps=[tuple(x) for x in np.argwhere(g)]
    res[f]={s:run2(8.37,gaps,s) for s in ('cold','hot')}; print(f,res[f],file=sys.stderr,flush=True)
locked=lambda r: any((v['chi33'] is None) or v['chi33']>0.02 for v in r.values())
V0=not locked(res[0])
out=dict(scan=res,V0='PASS' if V0 else 'FAIL')
if V0:
    out['E1']='PASS' if not locked(res[0.02]) else 'FAIL'
    out['E2']='PASS' if all(not locked(res[f]) for f in res if f<=0.10) else 'FAIL'
else: out['E1']=out['E2']='NOT SCORED (V0 failed)'
lf=[f for f in sorted(res) if locked(res[f])]; out['E3_lowest_lock_f']=lf[0] if lf else None
print(json.dumps(out,indent=1)); json.dump(out,open('stiffem2.json','w'),indent=1)
