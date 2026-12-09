import numpy as np, json
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
L=40; eps_c=0.02
P=[];idx={}
for j in range(L):
    for i in range(L):
        idx[(i,j)]=len(P); P.append([i+0.5*j,j*np.sqrt(3)/2])
P=np.array(P); c=P.mean(0); P=P-c
B=[]
for j in range(L):
    for i in range(L):
        for di,dj in ((1,0),(0,1),(-1,1)):
            if (i+di,j+dj) in idx: B.append((idx[(i,j)],idx[(i+di,j+dj)]))
B=np.array(B); r=np.hypot(*P.T)
# boundary = outermost ring of the rhombus -> use radius cut: fixed if r > 0.9*min half-size
Rfix=0.42*L*np.sqrt(3)/2; fixed=r>Rfix; driven=r<=3.0
N=len(P)
def solve(alive,ub):
    b=B[alive]; d=P[b[:,1]]-P[b[:,0]]; n=d/np.hypot(*d.T)[:,None]
    rows=[];cols=[];vals=[]
    for a_,b_,nn in zip(b[:,0],b[:,1],n):
        k=np.outer(nn,nn)
        for (p,q,s) in ((a_,a_,1),(b_,b_,1),(a_,b_,-1),(b_,a_,-1)):
            for x in range(2):
                for y in range(2): rows.append(2*p+x);cols.append(2*q+y);vals.append(s*k[x,y])
    K=coo_matrix((vals,(rows,cols)),shape=(2*N,2*N)).tocsr()
    con=np.zeros(2*N,bool); con[np.repeat(fixed|driven,2)]=True
    u=np.zeros(2*N); u[con]=ub[con]
    f=~con; Kff=K[f][:,f]; rhs=-K[f][:,con]@u[con]
    Kff=Kff+1e-9*coo_matrix((np.ones(f.sum()),(range(f.sum()),range(f.sum())))).tocsr()
    u[f]=spsolve(Kff,rhs); U=u.reshape(N,2)
    stretch=np.einsum('ij,ij->i',U[b[:,1]]-U[b[:,0]],n)/np.hypot(*d.T)
    return stretch
def run(mode):
    alive=np.ones(len(B),bool); res=[]
    phi=np.arctan2(P[:,1],P[:,0]); rh=P/np.maximum(r,1e-9)[:,None]
    for a in np.round(np.arange(0.01,0.31,0.01),2):
        prof=(-a*np.ones(N)) if mode=='lep' else a*np.cos(3*phi)
        U=np.zeros((N,2)); U[driven]=prof[driven,None]*rh[driven]; ub=U.ravel()
        while True:
            s=solve(alive,ub); ai=np.where(alive)[0]
            # only free-free or free-driven bonds can break (driven-driven bonds are the 'particle' itself)
            ok=~(driven[B[ai,0]]&driven[B[ai,1]])
            cand=np.where(ok&(s>eps_c))[0]
            if len(cand)==0: break
            alive[ai[cand[np.argmax(s[cand])]]]=False
        res.append((float(a),int((~alive).sum())))
    return res
lep=run('lep'); qrk=run('qrk')
ok=all(l[1]==0 for l,q in zip(lep,qrk) if q[1]>=10)
first=lambda R:next((a for a,n in R if n>0),None)
out=dict(lepton_broken=lep,quark_broken=qrk,first_crack_lepton=first(lep),first_crack_quark=first(qrk),A='PASS' if ok else 'FAIL')
print(json.dumps({k:v for k,v in out.items() if 'broken' not in k},indent=1)); print('lep',lep[::5]); print('qrk',qrk[::5])
json.dump(out,open('crackA.json','w'),indent=1)
