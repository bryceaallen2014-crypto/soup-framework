"""SEA-T2 hunt52 (pre-registered in sea/hunt52_predeclared.md)."""
import math, itertools, numpy as np
W=(51.3,52.9); h=0.0154
A={f"{k}*pi^{n}":k*math.pi**n for k in range(1,21) for n in range(4)}
B={f"2^{a} 3^{b} pi^{c} 2.096^{d}":2**a*3**b*math.pi**c*2.096**d
   for a in range(-3,4) for b in range(-3,4) for c in range(-2,4) for d in range(-2,3)}
def chance(vals):
    lo,hi=math.log(10),math.log(100); iv=sorted((math.log(v)-math.log(1+h),math.log(v)+math.log(1+h)) for v in vals if 9<v<110)
    cov=0;cur=None
    for a,b in iv:
        a,b=max(a,lo),min(b,hi)
        if a>=b: continue
        if cur and a<=cur[1]: cur[1]=max(cur[1],b)
        else:
            if cur: cov+=cur[1]-cur[0]
            cur=[a,b]
    if cur: cov+=cur[1]-cur[0]
    exact=cov/(hi-lo)
    rng=np.random.default_rng(7); t=np.exp(rng.uniform(lo,hi,1_000_000)); lv=np.log(np.array([v for v in vals if v>0]))
    lv.sort(); idx=np.searchsorted(lv,np.log(t)); hit=np.zeros(t.size,bool)
    for j in (idx-1,idx):
        j=np.clip(j,0,lv.size-1); hit|=np.abs(lv[j]-np.log(t))<=math.log(1+h)
    return exact,hit.mean()
for name,F in [("A",A),("B",B)]:
    hits=sorted(((v,k) for k,v in F.items() if W[0]<=v<=W[1]))
    ex,mc=chance(F.values())
    verdict="MISS" if not hits else ("HIT-SIGNIFICANT" if ex<0.05 else "HIT-NOT-SIGNIFICANT")
    print(f"Family {name}: {len(F)} values, P_chance exact {ex:.3f}, MC {mc:.3f} -> {verdict}")
    for v,k in hits[:12]: print(f"   {k:28s} = {v:.3f}")
    if len(hits)>12: print(f"   ... {len(hits)} hits in total")
    near=sorted(F.items(),key=lambda kv:abs(kv[1]-52.1))[:3]; print("   nearest:",", ".join(f"{k}={v:.2f}" for k,v in near))
