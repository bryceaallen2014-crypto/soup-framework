from fractions import Fraction as F
def table(p):
    N=p//2; T={}
    for k in range(-N,N+1):
        steps=(F(-1,2),F(1,2)) if k%2 else (-1,0,1); T[k]=[F(k,p)+s for s in steps]
    return N,T
def splits(k):   # cheapest way: |k| faults of size 1; splitting lowers k^2 whenever |k|>1
    return abs(k)>1
N,T=table(6); col={0:'none',1:'colour',2:'anticolour'}
for k in T: print(f'k={k:+d} turn {str(F(k,6)):>5}  {"fermion" if k%2 else "boson  "}  {col[k%3]:10s} charges',', '.join(map(str,T[k])),'| splits' if splits(k) else '| elementary')
known={(-3,F(0)):'neutrino',(-3,F(-1)):'electron',(1,F(2,3)):'up',(1,F(-1,3)):'down'}; known|={(-k,-q):'anti-'+n for (k,q),n in list(known.items())}
have={(k,q) for k in T for q in T[k]}; print('T1 misses:',[n for x,n in known.items() if x not in have] or 'none')
odd={x for x in have if x[0]%2}; print('   fermions beyond the known:',sorted(odd-set(known)) or 'none')
print('T2 elementary faults that are not known (k != 0):',[(k,str(q)) for k,q in have if k and not splits(k) and (k,q) not in known] or 'none')
print('T3 leptons survive splitting rule:',not splits(3)); print('T5 k=0 charges:',list(map(str,T[0])))
print('T4 baryon uud: k=3, charge',2*F(2,3)-F(1,3),'colour none, flip odd | antilepton k=3 charge 1, colour none, flip odd -> same labels')
print('one family: 3 colours x (1/6) + lepton (-1/2) =',3*F(1,6)-F(1,2),'turn; leptoquark of P12 (k=-2, Q=-1/3) present:',(-2,F(-1,3)) in have)
for p in (2,4,6,8,10,5):
    if p%2: print('p=%d: no flip possible (odd symmetry)'%p); continue
    n,t=table(p); print(f'p={p}: smallest fault charges',list(map(str,t[1] if n>1 else t[-1])),' half-turn charges',list(map(str,t[-n])) if n%2 else ' half turn is a BOSON: no leptons')
