import numpy as np, json, itertools
rng=np.random.default_rng(5); L=40
def ising(J,T=0.5,sweeps=200):
    s=rng.choice([-1,1],size=(L,L)); nb=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
    for _ in range(sweeps):
        for _ in range(L*L):
            i,j=rng.integers(L,size=2); h=sum(s[(i+a)%L,(j+b)%L] for a,b in nb); dE=2*J*s[i,j]*h
            if dE<=0 or rng.random()<np.exp(-dE/T): s[i,j]*=-1
    return s
def tri_bonds(s):  # list of (equal?) for 3 bonds of every up/down triangle
    out=[]
    for i in range(L):
        for j in range(L):
            A=s[i,j];B=s[(i+1)%L,j];C=s[i,(j+1)%L];D=s[(i+1)%L,(j+1)%L]
            for x,y,z in ((A,B,C),(B,C,D)): out.append((x==y,y==z,x==z))
    return out
# TB1: layers U (up quarks) and D (down quarks); quark sits on a bond if bond 'is a quark' under labelling lab
# lab='equal' -> quark where spins equal; lab='unequal' -> quark where unequal. Baryon = triangle with exactly 3 quarks total
# (U quarks + D quarks over its 3 edges, edges may host one quark from each layer). Charge = 2/3 nU - 1/3 nD.
res={}
layers={J:tri_bonds(ising(J)) for J in (+1,-1)}   # J=+1 AF (E=+J ss), J=-1 ferro
for (JU,JD,labU,labD) in itertools.product((1,-1),(1,-1),('equal','unequal'),('equal','unequal')):
    U=layers[JU];D=layers[JD]; charges=set()
    for bu,bd in zip(U,D):
        nU=sum(b if labU=='equal' else (not b) for b in bu); nD=sum(b if labD=='equal' else (not b) for b in bd)
        if nU+nD==3: charges.add(round(2/3*nU-1/3*nD,3))
    res[f'U:{"AF" if JU==1 else "F"}/{labU} D:{"AF" if JD==1 else "F"}/{labD}']=sorted(charges)
both=[k for k,v in res.items() if 1.0 in v and 0.0 in v]
TB1='PASS' if not both else 'FAIL'
# TB2: Z2 gauge sea: independent random bond bits b=+-1 (quark = bond with b=-1 ... label 'open'), flux = product
# single-layer gauge sea: quark on bond if b=-1 counts as up (+2/3) when flux=-1 triangle? Simplest: each bond bit IS the quark flavour:
# b=+1 -> up (+2/3), b=-1 -> down (-1/3). Triangle charge = 2/3 nU - 1/3 nD with nU+nD=3; flux = (-1)^nD.
bits=rng.choice([-1,1],size=(20000,3)); nD=(bits==-1).sum(1); nU=3-nD; q=np.round(2/3*nU-1/3*nD,3); flux=(-1)**nD
seen=sorted(set(q.tolist()))
# switching p (nD=1) -> n (nD=2): flip one bond: flux flips sign, charge changes by -1
sw=[]
for b in itertools.product((1,-1),repeat=3):
    b=np.array(b); nd=(b==-1).sum()
    if nd==1:
        for k in range(3):
            c=b.copy(); c[k]*=-1; nd2=(c==-1).sum()
            if nd2==2: sw.append(dict(flux_before=int((-1)**nd),flux_after=int((-1)**nd2),dq=round((2/3*(3-nd2)-nd2/3)-(2/3*(3-nd)-nd/3),3)))
TB2ok=(1.0 in seen) and (0.0 in seen) and all(s['flux_before']==-s['flux_after'] and abs(s['dq']+1)<1e-9 for s in sw)
out=dict(TB1_combinations=res,TB1_both_found=both,TB1=TB1,TB2_triangle_charges=seen,TB2_switches=sw[:3],TB2='PASS' if TB2ok else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('twoboundary.json','w'),indent=1)
