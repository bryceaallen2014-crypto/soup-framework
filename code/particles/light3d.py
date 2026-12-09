import numpy as np, json
rng=np.random.default_rng(21); L=6; S=4*L
fcc=[(0,0,0),(0,2,2),(2,0,2),(2,2,0)]
A=[];B=[]
for i in range(L):
    for j in range(L):
        for k in range(L):
            for f in fcc:
                p=np.array([4*i+f[0],4*j+f[1],4*k+f[2]]); A.append(p%S); B.append((p+1)%S)
pos=np.array(A+B); nA=len(A); idx={tuple(p):n for n,p in enumerate(pos)}
dvec=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
# bonds A_n -> B via dvec
bonds=[];bA=[];bB=[]
for n in range(nA):
    for d in dvec:
        m=idx[tuple((pos[n]+d)%S)]; bonds.append((n,m,d))
nb=len(bonds); bend=np.array([[a,b] for a,b,_ in bonds]); bdir=np.array([d for *_,d in bonds],float)/np.sqrt(3)
bmid=np.array([(pos[a]+d/2.0) for a,_,d in bonds])
inc=[[] for _ in range(len(pos))]
for e,(a,b,_) in enumerate(bonds): inc[a].append(e); inc[b].append(e)
# sigma=+1 means arrow A->B. Initial ice state: for each A node, bonds 0,1 out, 2,3 in  (out = A->B) -> need B nodes 2in2out too:
sig=np.zeros(nb,int)
for e in range(nb): sig[e]=1 if (e%4) in (0,1) else -1
def out_edges(v):
    o=[]
    for e in inc[v]:
        a,b=bend[e]
        if (sig[e]==1 and a==v) or (sig[e]==-1 and b==v): o.append(e)
    return o
def other(e,v): a,b=bend[e]; return b if a==v else a
def check():
    return all(len(out_edges(v))==2 for v in range(len(pos)))
print('initial ice ok', check())
hist=np.zeros(S)
def worm(record):
    v0=rng.integers(len(pos)); e=rng.choice(out_edges(v0)); sig[e]*=-1; h=other(e,v0); last=e
    steps=0
    while True:
        if record:
            d=(pos[h]-pos[v0])%S
            if d[1]==0 and d[2]==0: hist[d[0]]+=1
        outs=[x for x in out_edges(h) if x!=last]
        e=outs[rng.integers(len(outs))]; nxt=other(e,h); sig[e]*=-1; last=e
        if nxt==v0: return steps
        h=nxt; steps+=1
        if steps>10**6: raise RuntimeError
for _ in range(3000): worm(False)
print('ice after equil', check())
kx=2*np.pi/S
Sxx_kx=0;Sxx_ky=0;n=0
for m in range(1500):
    for _ in range(20): worm(True)
    E=sig[:,None]*bdir
    px=np.exp(1j*kx*bmid[:,0]); py=np.exp(1j*kx*bmid[:,1])
    Sxx_kx+=abs((E[:,0]*px).sum())**2; Sxx_ky+=abs((E[:,0]*py).sum())**2; n+=1
ratio=Sxx_kx/Sxx_ky
G=hist/hist.sum(); rr=np.arange(2,11,2); q=-np.polyfit(np.log(rr),np.log(G[rr]),1)[0]
out=dict(ice_ok=check(),pinch_ratio=ratio,D1='PASS' if ratio<0.2 else 'FAIL',G={int(r):float(G[r]) for r in range(0,13)},q=q,
 D2='PASS' if q<0.2 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('light3d.json','w'),indent=1)
