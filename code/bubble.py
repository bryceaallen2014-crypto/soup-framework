"""v246 (see bubble_predeclared.md): one light-speed vacuum bubble containing us - crossings, isotropy, onset anisotropy, 4-volume."""
import numpy as np, json
from scipy.integrate import quad
from scipy.interpolate import interp1d
Om,h=0.315,0.674; Orad=9.1e-5; OL=1-Om-Orad
H0=100*h/299792.458                      # 1/Mpc
E=lambda z: np.sqrt(Om*(1+z)**3+Orad*(1+z)**4+OL)
zs=np.concatenate([np.linspace(0,10,2001),np.geomspace(10.01,1200,2000)])
chi=np.array([quad(lambda x:1/E(x),0,z,limit=200)[0] for z in zs])/H0   # comoving distance Mpc
eta0=chi[-1]+quad(lambda x:1/E(x),1200,np.inf,limit=200)[0]/H0
eta_of_z=interp1d(zs,eta0-chi); z_of_eta=interp1d(eta0-chi,zs)
etaL=float(eta_of_z(1090))
rng=np.random.default_rng(246)
# sample nucleation events: eta_n in (etaL, eta0), position inside our past-bubble condition |x| < eta0 - eta_n,
# weight a^4 * volume; use rejection on a^4 with eta-volume (eta0-eta)^3
etas=np.linspace(etaL,eta0,20000); a=1/(1+z_of_eta(etas)); w=a**4*(eta0-etas)**3
cdf=np.cumsum(w); cdf/=cdf[-1]
V4=np.trapezoid(a**4*4/3*np.pi*(eta0-etas)**3,etas)*H0**4      # physical 4-volume in H0^-4
nev=1000; ndir=400; res=[]; ones=0; total=0; zn=[]
for k in range(nev):
    en=np.interp(rng.random(),cdf,etas); R=eta0-en
    r=R*rng.random()**(1/3); v=rng.normal(size=3); xn=r*v/np.linalg.norm(v); zn.append(float(z_of_eta(en)))
    dirs=rng.normal(size=(ndir,3)); dirs/=np.linalg.norm(dirs,axis=1)[:,None]
    # photon path x(eta) = n (eta0 - eta); inside(eta) iff eta > en and |x - xn| < eta - en
    eg=np.linspace(etaL,eta0,4000)
    X=dirs[:,None,:]*(eta0-eg)[None,:,None]
    inside=(eg[None,:]>en)&(np.linalg.norm(X-xn[None,None,:],axis=2)<(eg-en)[None,:])
    trans=np.abs(np.diff(inside.astype(int),axis=1)).sum(1)
    ones+=int(((trans==1)&inside[:,-1]&~inside[:,0]).sum()); total+=ndir
    # onset: emission time at which the path enters the bubble -> redshift of the wall along that direction
    idx=np.argmax(inside,axis=1); zw=z_of_eta(eg[idx]); res.append(float((zw.max()-zw.min())/zw.mean()))
out=dict(B1_fraction_exactly_one=ones/total,lines=total,B3_median_onset_anisotropy=float(np.median(res)),
         B3_quartiles=[float(np.percentile(res,25)),float(np.percentile(res,75))],B4_V4_H0units=float(V4),
         B4_median_nucleation_z=float(np.median(zn)),B4_nucleation_z_quartiles=[float(np.percentile(zn,25)),float(np.percentile(zn,75))])
out["grades"]=dict(B1=out["B1_fraction_exactly_one"]==1.0,B3=out["B3_median_onset_anisotropy"]>0.2)
json.dump(out,open("bubble.json","w"),indent=1); print(json.dumps(out,indent=1))
