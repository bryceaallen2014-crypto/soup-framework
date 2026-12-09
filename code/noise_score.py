import numpy as np, json
from multiprocessing import Pool
from wake5 import run
pts={'P1':(15,0.009,[0.50,0.96,1.41,1.82]),'P2':(15,0.012,[0.48,0.94,1.38]),'P3':(10,0.015,[0.99,1.32])}
SIG=[0,0.003,0.01,0.03]
def u_th(Me,R):
    t=np.load(f'orbit_theory_Me{Me}.npy'); return float(np.interp(R,t[:,0],t[:,1]))
def job(a):
    p,s,st,seed=a; Me,k,r=pts[p]
    if st=='A': x0,v0=(0,0),(0,0)
    else: x0,v0=(r[-1],0),(0,u_th(Me,r[-1]))
    t=run(Me,0.005,k,15000,sigma=s,x0=x0,v0=v0,seed=seed); rr=np.linalg.norm(t[2000:],axis=1)
    d=np.abs(rr[:,None]-np.array(r)); b=np.where(d.min(1)<=0.07,d.argmin(1),len(r))
    return p,s,st,np.bincount(b,minlength=len(r)+1).tolist()
if __name__=="__main__":
    jobs=[(p,s,st,sd) for p in pts for s in SIG for st in 'AB' for sd in range(3)]
    with Pool(2) as pool: res=pool.map(job,jobs)
    occ={}
    for p,s,st,c in res: occ.setdefault((p,s,st),np.zeros(len(c))); occ[(p,s,st)]+=c
    out={};TV={}
    for p in pts:
        for s in SIG:
            a=occ[(p,s,'A')]/occ[(p,s,'A')].sum(); b=occ[(p,s,'B')]/occ[(p,s,'B')].sum()
            tv=0.5*np.abs(a-b).sum(); rung=1-(a[-1]+b[-1])/2; TV[(p,s)]=(tv,rung)
            out[f'{p}_{s}']=dict(A=a.round(3).tolist(),B=b.round(3).tolist(),TV=tv,rung=rung)
            print(p,s,'A',a.round(2),'B',b.round(2),'TV',round(tv,3),'rung',round(rung,3))
    ok=[s for s in SIG[1:] if all(TV[(p,s)][0]<0.2 for p in pts)]
    E1=bool(ok); E2=sum(TV[(p,0)][0]>0.4 for p in pts)>=2
    E3=bool(ok) and all(TV[(p,ok[0])][1]>=0.6 for p in pts)
    print('E1',E1,ok,'E2',E2,'E3',E3,'PASS',E1 and E2 and E3)
    out['verdict']=dict(E1=E1,sig=ok,E2=bool(E2),E3=E3); json.dump(out,open('noise_results.json','w'))
