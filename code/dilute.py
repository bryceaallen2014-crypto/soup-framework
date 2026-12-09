import numpy as np, json, random, sys, math
src=open('lock.py').read(); exec(src.split('hexes={}')[0])
def mi(d): return ((d+S/2)%S)-S/2
c=0; dist=np.linalg.norm(mi(pos-pos[c]),axis=1)
def run(f,sweeps=2500,burn=500,seed=0):
    random.seed(seed); rr=np.random.default_rng(100+seed)
    gone=rr.random(N)<f
    protect=[c]+[m for m,e in nbr[c]]
    gone[protect]=False
    act=[e for e,(a,b,_) in enumerate(bonds) if not gone[a] and not gone[b]]
    nb_=[[(m,e) for m,e in nbr[n] if not gone[m]] if not gone[n] else [] for n in range(N)]
    s=[1 if t<2 else -1 for (_,_,t) in bonds]
    def charge(n): return sum(s[e] if n<nA else -s[e] for m,e in nb_[n])
    Q=[charge(n) if not gone[n] else 0 for n in range(N)]
    J=6.0; Jpin=50.0
    def E(n,q): return Jpin*(q-2)**2/4 if n==c else J*q*q/4
    def outs(n): return [(m,e) for m,e in nb_[n] if (s[e]==1)==(n<nA)]
    def worm():
        x=random.choice(live); seen={x:0}; ed=[]
        for _ in range(400):
            o=outs(x)
            if not o: return
            m,e=random.choice(o); ed.append(e)
            if m in seen:
                for g in ed[seen[m]:]: s[g]=-s[g]
                return
            seen[m]=len(ed); x=m
    live=[n for n in range(N) if not gone[n]]
    acc=np.zeros(N); k=0
    for sw in range(sweeps):
        for _ in range(len(act)):
            e=random.choice(act); a,b,_t=bonds[e]; v=s[e]
            qa,qb=Q[a]-2*v,Q[b]+2*v
            dE=E(a,qa)-E(a,Q[a])+E(b,qb)-E(b,Q[b])
            if dE<=0 or random.random()<math.exp(-dE): s[e]=-v; Q[a]=qa; Q[b]=qb
        for _ in range(30): worm()
        if sw>=burn: acc+=np.array(Q); k+=1
    mq=acc/k
    rr_=np.arange(0.5,12.01,0.5); qenc=[float(mq[dist<=r].sum()) for r in rr_]
    orph=int(sum(1 for n in live if len(nb_[n])%2==1))
    return dict(f=f,removed=int(gone.sum()),orphan_nodes=orph,orphan_per_node=orph/len(live),r=rr_.tolist(),Qenc=qenc,
                Qenc_3_5=float(np.mean([q for r,q in zip(rr_,qenc) if 3<=r<=5])))
res={}
for f in (0,0.01,0.026,0.05):
    res[f]=run(f); print(f,res[f]['removed'],res[f]['orphan_nodes'],round(res[f]['Qenc_3_5'],3),np.round(res[f]['Qenc'][:12],2),file=sys.stderr,flush=True)
out=dict(runs=res,V1='PASS' if res[0]['Qenc_3_5']>=1.2 else 'FAIL',V2='PASS' if res[0.026]['Qenc_3_5']>=1.2 else 'FAIL',
 trend={f:r['Qenc_3_5'] for f,r in res.items()})
print(json.dumps({k:v for k,v in out.items() if k!='runs'},indent=1)); json.dump(out,open('dilute.json','w'),indent=1)
