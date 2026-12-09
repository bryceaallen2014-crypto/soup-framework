import numpy as np, json, sys
fs=[float(x) for x in sys.argv[1].split(',')]; tag=sys.argv[2]
src=open('stiffem2.py').read().split('res={}\nfor f')[0]
exec(src)
out={}
for f in fs:
    g=np.random.default_rng(77).random(shape)<f; gaps=[tuple(x) for x in np.argwhere(g)]
    runs=[]
    for i,start in enumerate(('cold','cold','hot','hot')):
        seed=5001+int(round(f*10000))*10+i
        rng=np.random.default_rng(seed)
        globals()['rng']=rng
        r=run2(8.37,gaps,start); r.update(start=start,seed=seed)
        a,b=r['chi22'],r['chi33']
        ratio=(b/a) if (a and b and a>0) else None; r['ratio']=ratio
        r['verdict']='FREE' if ratio is not None and ratio<=0.5 else ('LOCKED' if ratio is not None and ratio>=0.7 and b>=0.01 else 'UNCLEAR')
        runs.append(r); print(f,start,round(a,4),round(b,4),ratio and round(ratio,2),r['verdict'],file=sys.stderr,flush=True)
    out[f]=runs
json.dump(out,open(f'hone_{tag}.json','w'),indent=1)
