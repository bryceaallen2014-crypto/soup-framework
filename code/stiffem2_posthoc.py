# NOT pre-registered: rerun the single outlier (f=0.02, annealed hot start) with two new random seeds.
src=open('stiffem2.py').read().split('res={}\nfor f')[0]
import numpy as np, json, sys
out=[]
for seed in (101,202):
    exec(src.replace('rng=np.random.default_rng(31)',f'rng=np.random.default_rng({seed})') if 'default_rng(31)' in src else src)
    rng=np.random.default_rng(seed)
    g=np.random.default_rng(77).random(shape)<0.02; gaps=[tuple(x) for x in np.argwhere(g)]
    r=run2(8.37,gaps,'hot'); r['seed']=seed; out.append(r); print(r,file=sys.stderr,flush=True)
json.dump(out,open('stiffem2_posthoc.json','w'),indent=1)
