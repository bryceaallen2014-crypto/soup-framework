"""v260 analysis (see coarse_predeclared.md)."""
import numpy as np, json
L=8.0
def windows(fn,col):
    d=np.loadtxt(fn if __import__("os").path.exists(fn) else fn+".gz"); sp=d[:,0].astype(int); eta=d[:,col]-d[:,col].mean()
    t,x,y,z=d[:,1],d[:,2],d[:,3],d[:,4]
    out={}
    for w in (1,2,4,8):
        k=int(L//w)
        it=np.minimum(((t+L)//w).astype(int),k-1); ix=np.minimum(((x+L/2)//w).astype(int),k-1)
        iy=np.minimum(((y+L/2)//w).astype(int),k-1); iz=np.minimum(((z+L/2)//w).astype(int),k-1)
        key=(((sp*k+it)*k+ix)*k+iy)*k+iz
        u,inv,cnt=np.unique(key,return_inverse=True,return_counts=True)
        avg=np.bincount(inv,weights=eta)/cnt
        sd=avg.std(ddof=1); out[w]=dict(N=float(cnt.mean()),std=float(sd),err=float(sd/np.sqrt(2*(len(avg)-1))),nwin=int(len(avg)))
    out["per_event"]=dict(N=1.0,std=float(eta.std(ddof=1)))
    return out
def gamma(o,ws=(2,4,8)):
    N=np.array([o[w]["N"] for w in ws]); s=np.array([o[w]["std"] for w in ws]); e=np.array([o[w]["err"] for w in ws])
    A=np.vstack([np.log(N),np.ones_like(N)]).T; W=np.sqrt((s/e)**2)
    c,*_=np.linalg.lstsq(A*W[:,None],np.log(s)*W,rcond=None); cov=np.linalg.inv((A*W[:,None]).T@(A*W[:,None]))
    return float(-c[0]),float(np.sqrt(cov[0,0])),float(np.exp(c[1]))
res={}
for tag,fn in (("eps0.05","coarse_e05.txt"),("eps0.1","coarse_e10.txt")):
    for wname,col in (("rest",5),("boost2",6)):
        o=windows(fn,col); g,ge,C=gamma(o); res[f"{tag}_{wname}"]=dict(windows={str(k):v for k,v in o.items()},gamma=g,gamma_err=ge,C=C)
main=res["eps0.05_rest"]; g=main["gamma"]
G1="PASS" if g>=0.40 else ("FAIL" if g<0.25 else "INCONCLUSIVE")
G2=all(abs(res[k]["gamma"]-g)<=0.1 for k in res)
# G3: v239 law with coarse-graining
v=json.load(open("stnoise.json")); C0,a,b=v["C"],v["a"],v["b"]; lP=1.616e-35
G3={}
for name,lam_m in (("LOFAR_30m",30.0),("km_1000m",1000.0)):
    lam=lam_m/lP; N=lam**4; target=(2*np.pi/lam)**2
    eps_max=(target/(C0*lam**b*N**(-g)))**(1/a)
    G3[name]=dict(eps_max=float(min(eps_max,1.0)),eps_max_raw=float(eps_max),l_k_min_m=float(max(eps_max,1e-300)**(-0.25)*lP))
resolved=all(G3[k]["l_k_min_m"]<1e-20 for k in G3)
# G4 sanity
pe=main["windows"]["per_event"]["std"]
w1=main["windows"]["1"]; pred_w1=pe*w1["N"]**(-g)
G4=dict(per_event_std=pe,v239_T6=0.5008,per_event_ok=bool(abs(pe/0.5008-1)<=0.25),
        w1_std=w1["std"],w1_pred=float(pred_w1),w1_ok=bool(abs(w1["std"]/pred_w1-1)<=0.30))
out=dict(results=res,G1=dict(gamma=g,gamma_err=main["gamma_err"],grade=G1),G2=dict(pass_=bool(G2),gammas={k:res[k]["gamma"] for k in res}),
         G3=dict(req=G3,grade="TENSION RESOLVED" if resolved else "TENSION STANDS"),G4=G4)
json.dump(out,open("coarse.json","w"),indent=1)
for k in res:
    print(k, "gamma=%.3f+-%.3f"%(res[k]["gamma"],res[k]["gamma_err"]), {w:(round(res[k]["windows"][w]["N"],1),round(res[k]["windows"][w]["std"],5)) for w in res[k]["windows"]})
print("G1",G1,"G2",G2); print("G3",json.dumps(G3)); print("G4",G4)
