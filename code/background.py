import numpy as np, json, sys
exec(open('bubble.py').read().split('# Step 0')[0])
def creutz_gaps(beta,gaps,L=12,therm=250,meas=240):
    X,B=setup(L,beta,gaps); U=rng.integers(0,3,(3,L,L,L))
    for _ in range(therm): sweep(U,X,B)
    acc=np.zeros((4,4)); k=0
    for t in range(meas):
        sweep(U,X,B)
        if t%3: continue
        for mu in range(3):
            for nu in range(3):
                if nu==mu: continue
                for R in range(1,3):
                    lr=sum(sh(U[mu],mu,i) for i in range(R))
                    for T in range(1,3):
                        lt=sum(sh(U[nu],nu,j) for j in range(T))
                        acc[R,T]+=re[(lr+sh(lt,mu,R)-sh(lr,nu,T)-lt)%3].mean()
        k+=6
    W=acc/k; v=W[2,2]*W[1,1]/(W[2,1]*W[1,2]); return float(-np.log(v)) if v>0 else None, float(W[1,1])
L=12; res={}
for f in (0,0.02,0.05,0.10,0.15,0.20):
    g=np.random.default_rng(99).random((L,L,L))<f
    gaps=[tuple(x) for x in np.argwhere(g)]
    cs,ps=creutz_gaps(1.125,gaps); ce,pe=creutz_gaps(1.257,gaps)
    res[f]=dict(n_gaps=len(gaps),strong_chi=cs,strong_plaq=ps,em_chi=ce,em_plaq=pe)
    print(f,res[f],file=sys.stderr)
ok=lambda v:v is not None
g1=any(ok(r['strong_chi']) and r['strong_chi']>=0.05 for r in res.values())
win=[f for f,r in res.items() if ok(r['strong_chi']) and r['strong_chi']>=0.05 and ok(r['em_chi']) and r['em_chi']<=0.01]
fs=sorted(res); g3=any(fs[i] in win and fs[i+1] in win for i in range(len(fs)-1))
out=dict(scan=res,G1='PASS' if g1 else 'FAIL',G2='PASS' if win else 'FAIL',window=win,G3='PASS' if g3 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('background.json','w'),indent=1)
