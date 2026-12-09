import numpy as np, json
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import shortest_path
rng=np.random.default_rng(7); s3=np.sqrt(3)
# honeycomb, edge length 1
a1=np.array([s3,0]); a2=np.array([s3/2,1.5]); N=90
P=[]
for i in range(-N,N+1):
    for j in range(-N,N+1):
        R=i*a1+j*a2
        if np.hypot(*R)<125: P+= [R, R+[0,1]]
P=np.array(P); T=cKDTree(P)
pr=np.array(list(T.query_pairs(1.0001)))
G=coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),shape=(len(P),)*2).tocsr()
deg=np.bincount(pr.ravel(),minlength=len(P))
print('nodes',len(P),'edges',len(pr),'interior degree',np.bincount(deg)[3])
def snap(x): return T.query(x)[1]
def ang_ok(p):
    for k in range(3):
        u=p[(k+1)%3]-p[k]; v=p[(k+2)%3]-p[k]
        if np.degrees(np.arccos(np.dot(u,v)/np.linalg.norm(u)/np.linalg.norm(v)))>=119: return False
    return True
def steinerE(p):
    a=np.linalg.norm(p[0]-p[1]);b=np.linalg.norm(p[1]-p[2]);c=np.linalg.norm(p[0]-p[2])
    u_=p[1]-p[0];v_=p[2]-p[0];A=abs(u_[0]*v_[1]-u_[1]*v_[0])/2
    return np.sqrt((a*a+b*b+c*c)/2+2*s3*A), (a+b+c)/2
M=4000
# QQbar
qq=[];dirs=[]
for _ in range(M):
    c=rng.uniform(-15,15,2); R=rng.uniform(20,60); th=rng.uniform(0,2*np.pi); u=np.array([np.cos(th),np.sin(th)])
    i,j=snap(c-u*R/2),snap(c+u*R/2); qq.append((i,j)); dirs.append(th)
# 3Q
tq=[]
while len(tq)<M:
    c=rng.uniform(-15,15,2); s=rng.uniform(12,35)
    p=c+rng.uniform(-1,1,(3,2))*s
    idx=[snap(x) for x in p]; q=P[idx]
    if len(set(idx))<3 or not ang_ok(q): continue
    L,_=steinerE(q)
    if 20<=L<=60*1.8: tq.append(idx)
pairs_out=[];y_out=[]
B=300
src=sorted(set([i for i,_ in qq]))
for k in range(0,len(qq),B):
    blk=qq[k:k+B]; D=shortest_path(G,unweighted=True,directed=False,indices=[i for i,_ in blk])
    for r,(i,j) in enumerate(blk): pairs_out.append((D[r,j],np.linalg.norm(P[i]-P[j])))
for k in range(0,len(tq),B//3):
    blk=tq[k:k+B//3]; ids=[x for t in blk for x in t]; D=shortest_path(G,unweighted=True,directed=False,indices=ids)
    for r,t in enumerate(blk):
        d=D[3*r:3*r+3]; Ly=(d.sum(0)).min()
        Ld=0.5*(d[0,t[1]]+d[1,t[2]]+d[0,t[2]])
        Le,Lde=steinerE(P[t]); y_out.append((Ly,Le,Ld,Lde))
pp=np.array(pairs_out); yy=np.array(y_out)
detP=pp[:,0]/pp[:,1]; detY=yy[:,0]/yy[:,1]
kappa=detY.mean()/detP.mean()
r_net=yy[:,0].mean()/yy[:,2].mean(); r_eu=yy[:,1].mean()/yy[:,3].mean()
th=np.array(dirs)%(np.pi/3); bins=np.digitize(th,np.linspace(0,np.pi/3,7))
aniso={int(b):float(detP[bins==b].mean()) for b in range(1,7)}
out=dict(kappa=kappa,detour_pair=detP.mean(),detour_Y=detY.mean(),G1='PASS' if 0.9<=kappa<=1.1 else 'FAIL',
 r_net=r_net,r_eu=r_eu,G2_ratio=r_net/r_eu,G2='PASS' if abs(r_net/r_eu-1)<=0.05 else 'FAIL',pair_detour_by_angle=aniso,
 detY_sd=detY.std(),detP_sd=detP.std())
print(json.dumps(out,indent=1)); json.dump(out,open('gapnet.json','w'),indent=1)
