import numpy as np, json, itertools
L=4; S=4*L
fcc=[(0,0,0),(0,2,2),(2,0,2),(2,2,0)]
A=[];cellA=[]
for i in range(L):
    for j in range(L):
        for k in range(L):
            for f in fcc: A.append(np.array([4*i+f[0],4*j+f[1],4*k+f[2]])%S)
A=np.array(A); B=(A+1)%S; pos=np.vstack([A,B]); nA=len(A); idx={tuple(p):n for n,p in enumerate(pos)}
dvec=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
bonds=[]; bidx={}
for n in range(nA):
    for t,d in enumerate(dvec):
        m=idx[tuple((pos[n]+d)%S)]; bidx[(n,m)]=len(bonds); bonds.append((n,m,t))
nb=len(bonds); nbr=[[] for _ in pos]
for e,(a,b,_) in enumerate(bonds): nbr[a].append((b,e)); nbr[b].append((a,e))
# enumerate 6-cycles (hexagons) through each site, canonical dedupe
hexes=set()
def dfs(start,cur,path_sites,path_edges):
    if len(path_edges)==6:
        return
    for nxt,e in nbr[cur]:
        if len(path_edges)==5 and nxt==start:
            key=frozenset(path_edges+[e])
            if len(key)==6: hexes.add((key,tuple(path_sites+[start]),tuple(path_edges+[e])))
            continue
        if nxt in path_sites: continue
        dfs(start,nxt,path_sites+[nxt],path_edges+[e])
for s in range(len(pos)): dfs(s,s,[s],[])
uniq={}
for key,sites,edges in hexes:
    if key not in uniq: uniq[key]=(sites,edges)
C=np.zeros((len(uniq),nb))
for r,(key,(sites,edges)) in enumerate(uniq.items()):
    for k in range(6):
        a,b=sites[k],sites[k+1]; e=edges[k]
        C[r,e]+= 1 if bonds[e][0]==a else -1
M=C.T@C
grad=np.zeros((nb,len(pos)))
for e,(a,b,_) in enumerate(bonds): grad[e,a]-=1; grad[e,b]+=1
print('hexagons',len(uniq),'per bond',(np.abs(C)>0).sum(0).mean(),'curl.grad max',np.abs(C@grad).max())
# Bloch: reference cell = A site 0 (cell origin); bonds of A site n at position R carry 4 types; but FCC has 4 A per cubic cell:
# use primitive description: every A site is a primitive cell; bond (n,t). M(k)_{t t'} = sum over A sites m: M[(0,t),(m,t')] e^{ik.(R_m-R_0)}
def Mk(k):
    out=np.zeros((4,4),complex)
    for t in range(4):
        row=M[bidx[(0,idx[tuple((pos[0]+dvec[t])%S)])]]
        for e in np.nonzero(row)[0]:
            a,_,tp=bonds[e]; R=((pos[a]-pos[0]+S//2)%S)-S//2
            out[t,tp]+=row[e]*np.exp(1j*k@R)
    return out
res={}
for name,dirn in (('100',[1,0,0]),('110',[1,1,0]),('111',[1,1,1])):
    u=np.array(dirn,float); u/=np.linalg.norm(u); rows=[]
    for kk in (0.01,0.02,0.04,0.1,0.3):
        w2=np.sort(np.linalg.eigvalsh(Mk(kk*u)).real); rows.append((kk,[float(x) for x in w2]))
    res[name]=rows
# F1/F2: two ~zero eigenvalues (gauge/longitudinal), two O(k^2) -> omega ~ k
F1=all(abs(r[1][0])<1e-9 and abs(r[1][1])<1e-9 for v in res.values() for r in v)
speeds={n:[float(np.sqrt(r[1][2])/r[0]) for r in v[:3]]+[float(np.sqrt(r[1][3])/r[0]) for r in v[:3]] for n,v in res.items()}
lin=all(np.ptp(s)/np.mean(s)<0.02 for s in speeds.values())
c={n:float(np.mean(s)) for n,s in speeds.items()}; iso=(max(c.values())-min(c.values()))/np.mean(list(c.values()))
out=dict(n_hexagons=len(uniq),eigs_omega2=res,F1='PASS' if F1 else 'FAIL',speed_over_k=speeds,F2='PASS' if (F1 and lin) else 'FAIL',
 c_by_direction=c,anisotropy=iso,F3='PASS' if iso<0.02 else 'FAIL',F4_c_lattice_units=float(np.mean(list(c.values()))))
print(json.dumps({k:v for k,v in out.items() if k!='eigs_omega2'},indent=1)); json.dump(out,open('flips.json','w'),indent=1)
