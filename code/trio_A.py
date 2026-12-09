import numpy as np, json, random, sys, math
random.seed(13)
src=open('lock.py').read()
exec(src.split('hexes={}')[0])
def mi(d): return ((d+S/2)%S)-S/2
c=0
mid=np.array([pos[a]+mi(pos[b]-pos[a])/2 for a,b,_ in bonds])
rel=mi(mid-pos[c]); rb=np.linalg.norm(rel,axis=1)
s=[1 if t<2 else -1 for (_,_,t) in bonds]
frozen=[False]*nb
def outs(n): return [(m,e) for m,e in nbr[n] if not frozen[e] and (s[e]==1)==(n<nA)]
def worm():
    x=random.randrange(N); seen={x:0}; edges=[]
    for _ in range(600):
        o=outs(x)
        if not o: return
        m,e=random.choice(o); edges.append(e)
        if m in seen:
            for f in edges[seen[m]:]: s[f]=-s[f]
            return
        seen[m]=len(edges); x=m
for _ in range(20000): worm()
sref=list(s)
def chain(order,burn=200,samples=300,gap=8):
    global s
    for e in range(nb): frozen[e]=False
    costs=[]
    for e in order:
        s=list(sref)
        for _ in range(burn): worm()
        hit=0
        for _ in range(samples):
            for _ in range(gap): worm()
            hit+= (s[e]==sref[e])
        p=max(hit,0.5)/samples; costs.append(-math.log(p)); frozen[e]=True
    return np.cumsum(costs)
ball_order=list(np.argsort(rb)); ball_order=[e for e in ball_order if rb[e]<=3.5]
cb=chain(ball_order)
ball={}
for R in (1.5,2.5,3.5):
    n=int((rb[ball_order]<=R).sum()); ball[R]=dict(bonds=n,cost=float(cb[n-1]) if n else 0.0)
print('ball',ball,file=sys.stderr)
rad=np.linalg.norm(rel[:,1:],axis=1); ax=np.abs(rel[:,0])
tube_set=[e for e in range(nb) if rad[e]<=1.5 and ax[e]<=6]
tube_order=sorted(tube_set,key=lambda e:ax[e])
ct=chain(tube_order); tube={}
for Lt in (4,8,12):
    n=sum(1 for e in tube_order if ax[e]<=Lt/2); tube[Lt]=dict(bonds=n,cost=float(ct[n-1]) if n else 0.0)
print('tube',tube,file=sys.stderr)
def inc(d): v=[x['cost'] for x in d.values()]; return all(b>a for a,b in zip(v,v[1:]))
per=[x['cost']/x['bonds'] for x in list(ball.values())+list(tube.values()) if x['bonds']>0]
spread=(max(per)-min(per))/np.mean(per)
# equal-bond comparison (report only)
nb_t=tube[12]['bonds']; cb_eq=float(cb[min(nb_t,len(cb))-1])
out=dict(ball=ball,tube=tube,per_bond=per,per_bond_spread=float(spread),
 A1='PASS' if inc(ball) and inc(tube) else 'FAIL',
 A2='volume-like' if spread<0.25 else 'shape-dependent',
 A3_ball35_cost=ball[3.5]['cost'],A3='PASS' if ball[3.5]['cost']>=150 else 'FAIL',
 report_equal_bonds=dict(bonds=nb_t,tube_cost=tube[12]['cost'],ball_cost=cb_eq))
print(json.dumps(out,indent=1)); json.dump(out,open('trio_A.json','w'),indent=1)
