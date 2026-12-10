"""v236 analysis: grade I1-I3 from the worm output (see icerule_predeclared.md)."""
import numpy as np, json, re
P=np.load("ice_points.npy"); deg=np.load("ice_deg.npy"); N=len(P); NB=60; W=0.6/NB
def load(fn):
    L={};T={};H=np.zeros(NB)
    for line in open(fn):
        m=re.match(r"k (\S+) (\S+) (\S+) L (\S+) T (\S+)",line)
        if m: L[tuple(map(int,m.groups()[:3]))]=float(m.group(4)); T[tuple(map(int,m.groups()[:3]))]=float(m.group(5))
        m=re.match(r"bin (\d+) (\S+)",line)
        if m: H[int(m.group(1))]=float(m.group(2))
    return L,T,H
runs=[load("ice_run1.txt"),load("ice_run2.txt")]
k1=[(1,0,0),(0,1,0),(0,0,1)]; k2=[k for k in runs[0][0] if k not in k1]
out={"I1_odd_degree_fraction":float((deg%2==1).mean())}
per=[]
for L,T,H in runs:
    l1=np.mean([L[k] for k in k1]); t1=np.mean([T[k] for k in k1]); t2=np.mean([T[k] for k in k2])
    per.append(dict(LoverT_half=l1/(t1/2), T1_over_T2=t1/t2))
out["I2_per_run"]=per
# pair counts per distance bin (minimum image)
cnt=np.zeros(NB)
for i in range(0,N,500):
    dd=P[i:i+500,None,:]-P[None,:,:]; dd-=np.round(dd); r=np.sqrt((dd**2).sum(-1)).ravel()
    b=(r/W).astype(int); b=b[(b<NB)&(r>0)]; cnt+=np.bincount(b,minlength=NB)
H=runs[0][2]+runs[1][2]; rc=(np.arange(NB)+0.5)*W
G=np.where(cnt>0,H/np.maximum(cnt,1),np.nan)
# periodic Coulomb Green's function, averaged over sample displacements in each bin
n=np.arange(-10,11); NN=np.array(np.meshgrid(n,n,n,indexing="ij")).reshape(3,-1).T; NN=NN[(NN**2).sum(1)>0]
k2n=(NN**2).sum(1); damp=np.exp(-(2*np.pi)**2*k2n*0.02**2/2)/(4*np.pi**2*k2n)
rng=np.random.default_rng(0); g=np.full(NB,np.nan)
for b in range(NB):
    r=rc[b]; v=rng.normal(size=(100,3)); v*=r/np.linalg.norm(v,axis=1)[:,None]
    g[b]=np.mean(np.cos(2*np.pi*v@NN.T)@damp)
sel=(rc>=0.08)&(rc<=0.5)&np.isfinite(G)&(G>0)
y=np.log(G[sel])
def r2(x,y):
    A=np.vstack([x,np.ones_like(x)]).T; c,res,*_=np.linalg.lstsq(A,y,rcond=None); yy=A@c
    return c, 1-((y-yy)**2).sum()/((y-y.mean())**2).sum()
cC,R2C=r2(g[sel],y); cE,R2E=r2(rc[sel],y)
far=G[(rc>=0.4)&(rc<0.5)].mean(); near=G[(rc>=0.1)&(rc<0.15)].mean()
out["I3"]=dict(coulomb_slope=float(cC[0]),coulomb_R2=float(R2C),exp_R2=float(R2E),exp_xi=float(-1/cE[0]) if cE[0]!=0 else None,
               deconfinement_ratio=float(far/near))
out["G_profile"]={f"{r:.3f}":float(x) for r,x in zip(rc,G) if np.isfinite(x)}
I2ok=all(p["LoverT_half"]<0.1 and 0.7<=p["T1_over_T2"]<=1.43 for p in per)
I3ok=cC[0]>0 and R2C>=0.9 and R2C>R2E and far/near>0.3
out["grades"]=dict(I1=bool(0.3<=out["I1_odd_degree_fraction"]<=0.7),I2=bool(I2ok),I3=bool(I3ok))
json.dump(out,open("icerule.json","w"),indent=1)
print(json.dumps({k:v for k,v in out.items() if k!="G_profile"},indent=1))
print("G(r):",[(f"{r:.2f}",round(x,4)) for r,x in zip(rc[::4],G[::4]) if np.isfinite(x)])
