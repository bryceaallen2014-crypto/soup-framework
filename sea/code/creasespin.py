"""S60 spin check. C1: central order-2 elements. C4: lowest-orbit three-crease states (order label antisymmetric)."""
from itertools import permutations, product
import numpy as np
from collections import Counter
# --- C1: a full rotation must act as a central element squaring to 1
def comp(a,b): return tuple(a[i] for i in b)
S3=list(permutations(range(3))); Z3=[(0,1,2),(1,2,0),(2,0,1)]
for n,G in (("Z3",Z3),("S3",S3)):
    e=(0,1,2); c=[g for g in G if all(comp(g,h)==comp(h,g) for h in G)]
    print(n,"centre size",len(c),"| central order-2 elements:",[g for g in c if g!=e and comp(g,g)==e])
c=[np.exp(2j*np.pi*k/3) for k in range(3)]   # centre of SU(3) (Schur): cube roots of 1
print("SU(3) centre: element equal to -1?",any(abs(z+1)<1e-9 for z in c))
# --- C4: total sign = (order label -1) * (rest). fermion tips -> rest symmetric; flipless (boson) tips -> rest antisymmetric
def dim_multiplicity(states,flavour,spin2,sym):
    """number of (anti)symmetric 3-body states with given flavour content and 2*Sz"""
    n=len(states); idx=list(product(range(n),repeat=3))
    sel=[t for t in idx if sorted(states[i][0] for i in t)==sorted(flavour) and sum(states[i][1] for i in t)==spin2]
    if not sel: return 0
    pos={t:i for i,t in enumerate(sel)}; P=np.zeros((len(sel),)*2)
    for p in permutations(range(3)):
        s=round(np.linalg.det(np.eye(3)[list(p)])) if not sym else 1
        for t in sel: P[pos[tuple(t[i] for i in p)],pos[t]]+=s/6
    return int(round(np.trace(P)))
fl=[(f,s) for f in "ud" for s in (1,-1)]; nf=[(f,0) for f in "ud"]
for name,F in (("uuu",'uuu'),("uud",'uud'),("udd",'udd'),("ddd",'ddd')):
    a=dim_multiplicity(fl,F,1,True); b=dim_multiplicity(fl,F,3,True)
    print(name,"| flip on tip: spin-3/2 x",b,", spin-1/2 x",a-b,"| no flip: states x",dim_multiplicity(nf,F,0,False))
    # wrong statistics control: spin-1/2 tips that do NOT exclude (rest antisymmetric)
    a=dim_multiplicity(fl,F,1,False); b=dim_multiplicity(fl,F,3,False)
    print("     control, flip but sharing allowed: spin-3/2 x",b,", spin-1/2 x",a-b)
# --- C3: placement -> parity of number of flips (even = whole spin, odd = half spin)
obj={"meson":(2,1,1),"baryon":(3,1,1),"meson after its trench splits":(4,2,2)}  # tips, trenches, closed wholes
for w,i in (("per tip",0),("per trench",1),("per closed whole",2)):
    print(w,{k:("half" if v[i]%2 else "whole") for k,v in obj.items()})
