import numpy as np, json, time, sys
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import shortest_path
rng=np.random.default_rng(7)
prog=open('packing_progress.txt','w')
def P(msg): prog.write(msg+'\n'); prog.flush(); print(msg,flush=True)

def contacts(x,box,d,tol):
    t=cKDTree(x,boxsize=box); pr=t.query_pairs(d*(1+tol),output_type='ndarray'); return pr

def jam(N=10000):
    box=np.array([1.0,1.0]); x=rng.random((N,2))
    phis=list(np.arange(0.60,0.80,0.02))+list(np.arange(0.80,0.90,0.002)); last=None
    for phi in phis:
        d=np.sqrt(4*phi/(np.pi*N))
        for it in range(400):
            t=cKDTree(x,boxsize=box); pr=t.query_pairs(d,output_type='ndarray')
            if len(pr)==0: E=0; break
            v=x[pr[:,0]]-x[pr[:,1]]; v-=np.round(v/box)*box
            r=np.linalg.norm(v,axis=1); ov=1-r/d
            E=np.mean(ov**2)*len(pr)/N
            if ov.max()<1e-5: break
            f=(ov/r)[:,None]*v*0.5*d
            dx=np.zeros_like(x); np.add.at(dx,pr[:,0],f); np.add.at(dx,pr[:,1],-f)
            x=(x+0.9*dx)%1.0
        P(f'phi {phi:.3f} E/N {E:.2e} iters {it}')
        if E>1e-8: return x,box,d,phi,last
        last=phi
    return x,box,d,phi,last

def hops_ratio(x,box,d,pr,nsrc=80,rmin=30,rmax=45,nb=18):
    N=len(x)
    A=coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),shape=(N,N)); A=(A+A.T).tocsr()
    deg=np.asarray((A>0).sum(1)).ravel(); good=np.where(deg>=3)[0]
    src=rng.choice(good,nsrc,replace=False)
    D=shortest_path(A,unweighted=True,indices=src)
    sums=np.zeros(nb); cnt=np.zeros(nb)
    for i,s in enumerate(src):
        v=x-x[s]; v-=np.round(v/box)*box; r=np.linalg.norm(v,axis=1)/d
        m=(r>rmin)&(r<rmax)&np.isfinite(D[i])
        ang=(np.degrees(np.arctan2(v[m,1],v[m,0]))%180); b=(ang//(180/nb)).astype(int)
        np.add.at(sums,b,D[i][m]/r[m]); np.add.at(cnt,b,1)
    prof=sums/cnt; return prof, prof.max()/prof.min()-1

def content(x,box,d,side=40,nang=12,npl=400):
    t=cKDTree(x,boxsize=box); means=[]
    for th in np.linspace(0,np.pi/2,nang,endpoint=False):
        c,s=np.cos(th),np.sin(th); ns=[]
        for _ in range(npl):
            c0=rng.random(2)*box; idx=t.query_ball_point(c0,side*d/np.sqrt(2)*1.01)
            v=x[idx]-c0; v-=np.round(v/box)*box
            u=v@np.array([[c,-s],[s,c]])
            ns.append(np.sum((np.abs(u[:,0])<side*d/2)&(np.abs(u[:,1])<side*d/2)))
        means.append(np.mean(ns))
    means=np.array(means); return means, (means.max()-means.min())/means.mean()

R={}
# lattices
n=100; d=1.0
g=np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2)*d+0.5
sq=(g.astype(float),np.array([n*d,n*d]))
rows=116; cols=100
hx=np.array([[(i+0.5*(j%2))*d,j*d*np.sqrt(3)/2] for j in range(rows) for i in range(cols)])+0.25
hexb=np.array([cols*d,rows*d*np.sqrt(3)/2])
for name,(x,box),phi in [('square',sq,np.pi/4),('hexagonal',(hx,hexb),np.pi/(2*np.sqrt(3)))]:
    pr=contacts(x,box,d,1e-6); prof,A=hops_ratio(x,box,d,pr); means,C=content(x,box,d)
    R[name]=dict(phi=phi,contacts_per_circle=2*len(pr)/len(x),P1_profile=prof.tolist(),P1_anisotropy=A,
                 P2_spread=C,P3_radius_lP=float(np.sqrt(4*phi/np.pi)))
    P(f'{name}: A={A:.4f} content spread={C:.4f}')
t0=time.time(); x,box,dj,phi_over,phiJ=jam()
d=np.sqrt(4*phiJ/(np.pi*len(x)))*1.0; dc=np.sqrt(4*phi_over/(np.pi*len(x)))
pr=contacts(x,box,dc,1e-6)
deg=np.bincount(pr.ravel(),minlength=len(x))
prof,A=hops_ratio(x,box,dc,pr); means,C=content(x,box,dc)
# crystallinity: bond-orientational order psi6
t=cKDTree(x,boxsize=box); psi=[]
for i in range(0,len(x),5):
    nb=[j for j in t.query_ball_point(x[i],dc*1.05) if j!=i]
    if len(nb)<3: continue
    v=x[nb]-x[i]; v-=np.round(v/box)*box; psi.append(abs(np.mean(np.exp(6j*np.arctan2(v[:,1],v[:,0])))))
R['random_jammed']=dict(phi_J=phiJ,contacts_per_circle=float(np.mean(deg[deg>=3])),rattlers_frac=float(np.mean(deg<3)),
    psi6_mean=float(np.mean(psi)),P1_profile=prof.tolist(),P1_anisotropy=A,P2_spread=C,
    P3_radius_lP=float(np.sqrt(4*phiJ/np.pi)),seconds=time.time()-t0)
P(f'random: phiJ={phiJ:.3f} A={A:.4f} spread={C:.4f} psi6={np.mean(psi):.3f}')
for k,v in R.items():
    v['P1']='PASS' if v['P1_anisotropy']<0.02 else 'FAIL'; v['P2']='PASS' if v['P2_spread']<0.01 else 'FAIL'
R['random_jammed']['P3']='PASS' if abs(R['random_jammed']['P3_radius_lP']-1)<0.05 else 'FAIL'
json.dump(R,open('packing.json','w'),indent=1,default=float); P('DONE')
np.save('packing_random.npy',x)
