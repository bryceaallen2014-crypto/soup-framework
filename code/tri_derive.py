"""v241 derivation step (disclosed): energy-like divergence S_E + S_B for monomial weights e^{-xi} xi^k, k = 0..5.
Only the SUM S_E + S_B is examined here; the ratio S_E/S_B (the Maxwell test) is held back for the cold test."""
import numpy as np, json, sys
exec(open('tri.py').read().split('out={}')[0])
ds=[0.08,0.04,0.02,0.01,0.005]
res={}
for k in range(6):
    Wk=lambda xi,k=k: np.exp(-xi)*xi**k
    res[k]=[sum(run(d,Wk)) for d in ds]
    print(k,["%.4e"%x for x in res[k]],flush=True)
json.dump(dict(deltas=ds,sums={str(k):v for k,v in res.items()}),open("tri_derive.json","w"),indent=1)
