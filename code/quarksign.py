"""v273 (see quarksign_predeclared.md)."""
import numpy as np, json
P=dict(u=2.16e-3,d=4.70e-3,s=93.5e-3,c=1.2730,b=4.183,t=172.57); Z=dict(u=1.23e-3,d=2.67e-3,s=53.16e-3,c=0.620,b=2.839,t=168.26)
def Qs(ms,neg):
    ms=np.asarray(ms,float); r=np.sqrt(ms); r[neg]*=-1; return ms.sum()/r.sum()**2
out={}
for fam in ("uct","dsb"):
    out[fam]={}
    for neg in range(3):
        out[fam][f"neg_{fam[neg]}"]={n:Qs([S[x] for x in fam],neg) for n,S in (("P",P),("Z",Z))}
    out[fam]["pass"]=any(all(abs(v-2/3)<0.01 for v in d.values()) for d in out[fam].values() if isinstance(d,dict))
rng=np.random.default_rng(273); m=np.exp(rng.uniform(np.log(1e-3),np.log(175),size=(200000,3)))
hit=np.zeros(len(m),bool)
for neg in range(3):
    r=np.sqrt(m); r[:,neg]*=-1; q=m.sum(1)/r.sum(1)**2; hit|=np.abs(q-2/3)<0.01
out["p_random_hit_per_family"]=float(hit.mean())
for k,v in out.items(): print(k,v)
json.dump(out,open("quarksign.json","w"),indent=1,default=bool)
