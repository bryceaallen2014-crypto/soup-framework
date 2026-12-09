import numpy as np, json, random, sys, math
random.seed(11)
src=open('lock.py').read()
exec(src.split('hexes={}')[0])       # lattice, bonds, nbr
def mi(d): return ((d+S/2)%S)-S/2
c=0
dist=np.linalg.norm(mi(pos-pos[c]),axis=1)
bond_sign_A=[1]*nb
def run(Jin,Jout,Rb=7.0,sweeps=2500,burn=500):
    J=np.where(dist<Rb,Jin,Jout); Jpin=50.0
    s=[1 if t<2 else -1 for (_,_,t) in bonds]
    Q=[0]*N
    def outs(n): return [(m,e) for m,e in nbr[n] if (s[e]==1)==(n<nA)]
    def worm():
        x=random.randrange(N); seen={x:0}; edges=[]
        for _ in range(400):
            o=outs(x)
            if not o: return
            m,e=random.choice(o); edges.append(e)
            if m in seen:
                for f in edges[seen[m]:]: s[f]=-s[f]
                return
            seen[m]=len(edges); x=m
    def siteE(n,q): return (Jpin*(q-2)**2/4) if n==c else J[n]*q*q/4
    for _ in range(300): worm()
    acc=np.zeros(N); k=0
    order=np.argsort(dist)
    for sw in range(sweeps):
        for _ in range(nb):
            e=random.randrange(nb); a,b,_t=bonds[e]; v=s[e]
            qa,qb=Q[a]-2*v,Q[b]+2*v
            dE=siteE(a,qa)-siteE(a,Q[a])+siteE(b,qb)-siteE(b,Q[b])
            if dE<=0 or random.random()<math.exp(-dE):
                s[e]=-v; Q[a]=qa; Q[b]=qb
        for _ in range(30): worm()
        if sw>=burn: acc+=np.array(Q); k+=1
    mq=acc/k
    rr=np.arange(0.5,12.01,0.5)
    qenc=[float(mq[dist<=r].sum()) for r in rr]
    return dict(r=rr.tolist(),Qenc=qenc,Qcentre=float(mq[c]),charge_density_in=float(np.abs(mq[dist<Rb]).mean()))
def avg(res,lo,hi): return float(np.mean([q for r,q in zip(res['r'],res['Qenc']) if lo<=r<=hi]))
cond=run(0.5,6.0); print('cond',np.round(cond['Qenc'],2),file=sys.stderr)
ctrl=run(6.0,6.0); print('ctrl',np.round(ctrl['Qenc'],2),file=sys.stderr)
b1=avg(cond,3,5); b2=avg(cond,8.5,10); b3=avg(ctrl,3,5)
out=dict(condensed=cond,control=ctrl,B1_value=b1,B2_value=b2,B3_value=b3,
 B1='PASS' if b1<=0.6 else 'FAIL',B2='PASS' if b2>=1.4 else 'FAIL',B3='PASS' if b3>=1.2 else 'FAIL')
print(json.dumps({k:v for k,v in out.items() if k not in('condensed','control')}))
json.dump(out,open('trio_B.json','w'),indent=1)
