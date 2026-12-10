"""v239 analysis (see stnoise_predeclared.md). Column 3 = Re B for the rest wave."""
import numpy as np, json
def sd(fn):
    x=np.loadtxt(fn)[:,3]; s=x.std(ddof=1); return s, s/np.sqrt(2*(len(x)-1))
A={e:sd(f"noiseA_{e}.txt") for e in ("0.2","0.1","0.05","0.025")}
B={T:sd(f"noiseB_{T}.txt") for T in ("6","8","10","12")}
def fit(xs,ys,es):
    lx,ly=np.log(xs),np.log(ys); w=(ys/es)**2
    Aa=np.vstack([lx,np.ones_like(lx)]).T*np.sqrt(w)[:,None]; c,*_=np.linalg.lstsq(Aa,ly*np.sqrt(w),rcond=None)
    cov=np.linalg.inv(Aa.T@Aa); return c, np.sqrt(np.diag(cov))
ea=np.array([float(e) for e in A]); sa=np.array([A[e][0] for e in A]); da=np.array([A[e][1] for e in A])
tb=np.array([float(t) for t in B]); sb=np.array([B[t][0] for t in B]); db=np.array([B[t][1] for t in B])
(ca,ia),(ea_,eia)=fit(ea,sa,da); (cb,ib),(eb_,eib)=fit(tb,sb,db)
# combined law std = C eps^a T^b anchored at eps=0.05, T=8
C=B["8"][0]/(0.05**ca*8**cb)
lP=1.616e-35; out=dict(scanA={e:list(map(float,A[e])) for e in A},scanB={t:list(map(float,B[t])) for t in B},
    a=float(ca),a_err=float(ea_),b=float(cb),b_err=float(eb_),C=float(C))
req={}
for name,lam_m in (("visible_500nm",5e-7),("radio_1m",1.0)):
    lam=lam_m/lP; target=(2*np.pi/lam)**2
    eps_max=(target/(C*lam**cb))**(1/ca)          # noise <= target
    lk=eps_max**(-0.25)*lP
    req[name]=dict(eps_max=float(eps_max),l_k_min_m=float(lk))
out["N3"]=req
out["grades"]=dict(N1=bool(abs(ca-1.25)<=0.25),N2=bool(abs(cb-1.0)<=0.25),
                   N3_kill_flag=bool(any(v["l_k_min_m"]>1e-19 for v in req.values())))
json.dump(out,open("stnoise.json","w"),indent=1); print(json.dumps(out,indent=1))
