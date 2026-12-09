import numpy as np, json
src=open('flips.py').read().split('M=C.T@C')[0]   # builds lattice (L=4) and hexagon list 'uniq'
ns={}; exec(src,ns)
pos,bonds,uniq,nbr=ns['pos'],ns['bonds'],ns['uniq'],ns['nbr']
nb=len(bonds); N=len(pos); rng=np.random.default_rng(41)
bend=np.array([[a,b] for a,b,_ in bonds]); inc=[[] for _ in range(N)]
for e,(a,b) in enumerate(bend): inc[a].append(e); inc[b].append(e)
sig=np.array([1 if bonds[e][2] in (0,1) else -1 for e in range(nb)])
def outs(v): return [e for e in inc[v] if (sig[e]==1 and bend[e][0]==v) or (sig[e]==-1 and bend[e][1]==v)]
def other(e,v): a,b=bend[e]; return b if a==v else a
assert all(len(outs(v))==2 for v in range(N))
def worm():
    v0=rng.integers(N); e=outs(v0)[rng.integers(2)]; sig[e]*=-1; h=other(e,v0); last=e
    while True:
        o=[x for x in outs(h) if x!=last]; e=o[rng.integers(len(o))]; nxt=other(e,h); sig[e]*=-1; last=e
        if nxt==v0: return
        h=nxt
hexs=list(uniq.values())
def flippable(sites,edges):
    # arrows alternate around the ring = each consecutive edge traversed in alternating direction w.r.t. arrow
    d=[]
    for k in range(6):
        a=sites[k]; e=edges[k]; arrow_from=bend[e][0] if sig[e]==1 else bend[e][1]
        d.append(1 if arrow_from==a else -1)
    return all(d[k]==d[0] for k in range(6))   # all arrows head the same way round the ring = circulating loop
for _ in range(5000): worm()
ps=[]
for m in range(800):
    for _ in range(10): worm()
    ps.append(np.mean([flippable(s,e) for s,e in hexs]))
p=float(np.mean(ps)); R2=1/p; R1=2/np.log2(1.5)
out=dict(nodes=N,rings=len(hexs),rings_per_node=len(hexs)/N,R1=R1,p_flip=p,p_err=float(np.std(ps)/np.sqrt(len(ps))),R2=R2,target=20.46,
 R1_result='PASS' if abs(R1/20.46-1)<=0.05 else 'FAIL',R2_result='PASS' if abs(R2/20.46-1)<=0.05 else 'FAIL',
 alpha_inv_R1=4*np.pi*np.sqrt(R1),alpha_inv_R2=4*np.pi*np.sqrt(R2))
print(json.dumps(out,indent=1)); json.dump(out,open('tick.json','w'),indent=1)
