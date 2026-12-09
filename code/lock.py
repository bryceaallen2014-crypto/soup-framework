import numpy as np, json, random, sys
from collections import deque
random.seed(1); np.random.seed(1)
L=6; S=4*L
fcc=[(0,0,0),(0,2,2),(2,0,2),(2,2,0)]
A=[]
for i in range(L):
    for j in range(L):
        for k in range(L):
            for f in fcc: A.append(np.array([4*i+f[0],4*j+f[1],4*k+f[2]])%S)
A=np.array(A); B=(A+1)%S; pos=np.vstack([A,B]); nA=len(A); N=len(pos); idx={tuple(p):n for n,p in enumerate(pos)}
dvec=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
bonds=[]
for n in range(nA):
    for t,d in enumerate(dvec): bonds.append((n,idx[tuple((pos[n]+d)%S)],t))
nb=len(bonds); nbr=[[] for _ in range(N)]
for e,(a,b,_) in enumerate(bonds): nbr[a].append((b,e)); nbr[b].append((a,e))
hexes={}
def dfs(start,cur,ps,pe):
    for nxt,e in nbr[cur]:
        if len(pe)==5:
            if nxt==start:
                key=frozenset(pe+[e])
                if len(key)==6 and key not in hexes: hexes[key]=(ps+[start],pe+[e])
            continue
        if nxt in ps: continue
        dfs(start,nxt,ps+[nxt],pe+[e])
for s0 in range(N): dfs(s0,s0,[s0],[])
H=[];G=[];HS=[]
for key,(sites,edges) in hexes.items():
    H.append(edges); HS.append(sites[:6]); G.append([1 if bonds[edges[k]][0]==sites[k] else -1 for k in range(6)])
H=np.array(H);G=np.array(G);HS=np.array(HS); nh=len(H)
print('nodes',N,'rings',nh,file=sys.stderr)
hexsites=[set(x) for x in HS.tolist()]
Hl=H.tolist();Gl=G.tolist()
def mi(d): return ((d+S/2)%S)-S/2
hcent=np.array([pos[HS[r,0]]+mi(pos[HS[r]]-pos[HS[r,0]]).mean(0) for r in range(nh)])
# spins: +1 = arrow A->B
def ice(): return [1 if t<2 else -1 for (_,_,t) in bonds]
def charge(s,n):
    q=0
    for m,e in nbr[n]:
        q+= s[e] if n<nA else -s[e]
    return q
def flippable(s,r):
    h=Hl[r];g=Gl[r]; v=g[0]*s[h[0]]
    for k in range(1,6):
        if g[k]*s[h[k]]!=v: return False
    return True
def ringflip(s,r):
    for e in Hl[r]: s[e]=-s[e]
def ringsweep(s,n):
    for _ in range(n):
        r=random.randrange(nh)
        if flippable(s,r): ringflip(s,r)
def outs(s,n):
    return [(m,e) for m,e in nbr[n] if (s[e]==1)==(n<nA)]

def worm(s,n=1):
    for _ in range(n):
        x=random.randrange(N); path=[x]; seen={x:0}; edges=[]
        while True:
            m,e=random.choice(outs(s,x)); edges.append(e)
            if m in seen:
                for f in edges[seen[m]:]: s[f]=-s[f]
                break
            seen[m]=len(edges); path.append(m); x=m
s=ice(); assert all(charge(s,n)==0 for n in range(N))
worm(s,3000)
for _ in range(60): ringsweep(s,nh)
# ---- baseline flip rate without charges
def measure(s,sweeps):
    acc=np.zeros(nh)
    for _ in range(sweeps):
        ringsweep(s,nh)
        acc+=np.array([flippable(s,r) for r in range(nh)])
    return acc/sweeps
# ---- place a charge pair half a box apart via a directed path
def outs(s,n):  # bonds whose arrow points away from n
    return [(m,e) for m,e in nbr[n] if (s[e]==1)==(n<nA)]
def place_far(s,src):
    prev={src:None}; dq=deque([src])
    while dq:
        x=dq.popleft()
        for m,e in outs(s,x):
            if m not in prev: prev[m]=(x,e); dq.append(m)
    best=max(prev,key=lambda n: np.linalg.norm(mi(pos[n]-pos[src])))
    x=best
    while prev[x] is not None:
        p,e=prev[x]; s[e]=-s[e]; x=p
    return best
src=0; dst=place_far(s,src)
ch=[n for n in range(N) if charge(s,n)!=0]
print('charges at',ch,[charge(s,n) for n in ch],'sep',np.linalg.norm(mi(pos[dst]-pos[src])),file=sys.stderr)
assert sorted(ch)==sorted([src,dst])
for _ in range(40): ringsweep(s,nh)
SW=int(sys.argv[1]) if len(sys.argv)>1 else 300
rate=measure(s,SW)
assert all(charge(s,n)==0 for n in range(N) if n not in (src,dst))
d=np.array([min(np.linalg.norm(mi(hcent[r]-pos[c])) for c in (src,dst)) for r in range(nh)])
touch=np.array([(src in hexsites[r]) or (dst in hexsites[r]) for r in range(nh)])
far=d>7; rfar=rate[far].mean()
core=rate[touch].mean()/rfar
bins=[(1.5,2.5),(2.5,3.5),(3.5,4.5),(4.5,5.5),(5.5,7)]
prof=[]
for lo,hi in bins:
    m=(~touch)&(d>=lo)&(d<hi)
    if m.sum(): prof.append(dict(r=float(d[m].mean()),n=int(m.sum()),deficit=float(1-rate[m].mean()/rfar),
                               err=float(rate[m].std()/np.sqrt(m.sum())/rfar)))
# fit A r^-p on positive deficits
pts=[p for p in prof if p['deficit']>0]
if len(pts)>=2:
    x=np.log([p['r'] for p in pts]); y=np.log([p['deficit'] for p in pts]); pfit=-np.polyfit(x,y,1)[0]
else: pfit=None
# ---- lock test
def hop(s,c):
    q=charge(s,c); opts=[(m,e) for m,e in nbr[c] if ((s[e]==1)==(c<nA))==(q>0)]  # bonds reducing |q| here
    m,e=random.choice(opts); qm=charge(s,m)
    if qm*q>0: return c,False      # would make double charge: reject
    s[e]=-s[e]
    if qm!=0: return None,True     # annihilated with opposite charge
    return m,False
def lock_run(s0,mode,steps=200):
    s=list(s0)
    if mode=='far':
        a=0; b=place_far(s,a)
    else:
        a=0; m,e=outs(s,0)[0]; s[e]=-s[e]; b=m
    cs=[a,b]; lone=0
    if mode=='tight':
        for i in range(2):
            n,ann=hop(s,cs[i])
            if ann: return dict(annihilated=True,step=0,lone=0)
            cs[i]=n
    for t in range(1,steps+1):
        for i in range(2):
            n,ann=hop(s,cs[i])
            if ann:
                tot=sum(1 for x in range(N) if charge(s,x)!=0)
                return dict(annihilated=True,step=t,lone=int(tot!=0))
            cs[i]=n
        ringsweep(s,nh//20)
    tot=[x for x in range(N) if charge(s,x)!=0]
    lone+= int(len(tot)!=2)
    return dict(annihilated=False,step=steps,lone=lone)
s_ice=ice(); worm(s_ice,3000)
for _ in range(60): ringsweep(s_ice,nh)
R={'far':[], 'tight':[]}
for mode in R:
    for k in range(40):
        st=list(s_ice); worm(st,200); ringsweep(st,nh//2)
        R[mode].append(lock_run(st,mode))
surv=1-np.mean([r['annihilated'] for r in R['far']])
untie=np.mean([r['annihilated'] for r in R['tight']])
lone=sum(r['lone'] for v in R.values() for r in v)
out=dict(nodes=N,rings=nh,sweeps=SW,rate_far=float(rfar),rate_core_ratio=float(core),core_slowdown=float(1/core),
 profile=prof,p_fit=pfit,
 Z1='PASS' if core<0.9 else 'FAIL',
 Z2=('field-energy' if pfit is not None and 3<=pfit<=5 else 'gravity-like' if pfit is not None and 0.5<=pfit<=1.5 else 'neither'),
 Z3='PASS' if 1/core>=10 else 'FAIL',
 L1_survival=float(surv),L1='PASS' if surv>=0.95 else 'FAIL',
 L2_untie_fraction=float(untie),L2='PASS' if untie>=0.5 else 'FAIL',
 L2_median_step=float(np.median([r['step'] for r in R['tight'] if r['annihilated']])) if untie>0 else None,
 L3_lone_vanishings=int(lone),L3='PASS' if lone==0 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('lock.json','w'),indent=1)
