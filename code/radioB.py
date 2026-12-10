"""v257 (see radioB_predeclared.md)."""
import numpy as np, json
exec(open('bubble.py').read().split('nev=1000')[0])   # cosmology, sampling grid, z_of_eta, eta0, etaL, cdf, etas
rng=np.random.default_rng(257)
zg=np.linspace(0.001,4,800); nz=zg**2*np.exp(-zg/0.7); nz/=np.trapezoid(nz,zg); cum=np.concatenate([[0],np.cumsum(0.5*(nz[1:]+nz[:-1])*np.diff(zg))])
F=lambda z: np.interp(z,zg,cum)
eg=np.linspace(etaL,eta0,4000); zeg=z_of_eta(eg)
N3=[]; fm=[]
for k in range(300):
    en=np.interp(rng.random(),cdf,etas); R=eta0-en
    r=R*rng.random()**(1/3); v=rng.normal(size=3); xn=r*v/np.linalg.norm(v)
    dirs=rng.normal(size=(400,3)); dirs/=np.linalg.norm(dirs,axis=1)[:,None]
    X=dirs[:,None,:]*(eta0-eg)[None,:,None]
    inside=(eg[None,:]>en)&(np.linalg.norm(X-xn[None,None,:],axis=2)<(eg-en)[None,:])
    idx=np.argmax(inside,axis=1); zw=zeg[idx]        # onset redshift per direction
    zstars=np.linspace(0,4,401)
    mis=[np.mean(np.abs(F(zw)-F(zs))) for zs in zstars]   # fraction of sources between z_w(n) and z*
    f=min(mis); fm.append(f); N3.append((3*45.9/0.209)**2/max(f,1e-12))
N3=np.array(N3)
out=dict(median_N3=float(np.median(N3)),IQR=[float(np.percentile(N3,25)),float(np.percentile(N3,75))],
         median_f_mis=float(np.median(fm)),ratio_to_v222=[float(np.median(N3)/6e5),float(np.median(N3)/4e5)],
         frac_below_1e6=float(np.mean(N3<1e6)))
json.dump(out,open('radioB.json','w'),indent=1); print(json.dumps(out,indent=1))
