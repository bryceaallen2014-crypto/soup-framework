"""SEA-T4 emlambda (pre-registered in sea/emlambda_predeclared.md)."""
import math
G=6.67430e-11;hbar=1.054571817e-34;c=2.99792458e8;alpha=1/137.035999
me=9.1093837e-31;mmu=1.8835316e-28;mpi=2.48806e-28;mp=1.67262192e-27
H0=67.4e3/3.0857e22;Lobs=3*0.685*H0**2/c**2
def lam(m,f): return f*G**2*m**6/hbar**4
def fam(ms): return [(f"{n} a^{k}{' 8pi' if f>1 else ''}",lam(m*alpha**k,f)) for n,m in ms for k in range(-2,3) for f in (1,8*math.pi)]
w=math.log10(2)
def chance(vals):
    L=sorted(math.log10(v) for v in vals); lo,hi=L[0]-w,L[-1]+w
    iv=sorted((x-w,x+w) for x in L); cov=0; cur=None
    for a,b in iv:
        if cur and a<=cur[1]: cur[1]=max(cur[1],b)
        else:
            if cur: cov+=cur[1]-cur[0]
            cur=[a,b]
    cov+=cur[1]-cur[0]; return cov/(hi-lo)
print(f"Lambda_obs = {Lobs:.3e} m^-2")
for name,ms in [("A",[("m_e",me)]),("B",[("m_e",me),("m_mu",mmu),("m_pi",mpi),("m_p",mp)])]:
    F=fam(ms); pc=chance([v for _,v in F]); hits=[(k,v) for k,v in F if abs(math.log10(v/Lobs))<=w]
    print(f"Family {name}: {len(F)} trials, P_chance = {pc:.3f}")
    for k,v in sorted(F,key=lambda kv:abs(math.log10(kv[1]/Lobs)))[:4]:
        print(f"   {k:16s} Lambda = {v:.3e}  ratio {v/Lobs:.3f}{'  HIT' if abs(math.log10(v/Lobs))<=w else ''}")
    if name=="A": print("   verdict:", "MISS" if not hits else ("HIT-SIGNIFICANT" if pc<0.05 else "HIT-NOT-SIGNIFICANT"))
