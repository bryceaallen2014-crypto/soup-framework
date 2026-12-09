import numpy as np, json
exec(open('onemodel.py').read().split("res={}")[0])
def barrier_uniform(a):
    a_link,a_site,E,grad=make(0); a_link[:]=a; a_site[:]=a
    xs,E0=relax(E,grad,x0.copy()); xs,E0=relax(E,grad,xs)
    th=np.concatenate([[0.0],xs,[4*np.pi]]); d=np.diff(th); best=None
    for j in np.argsort(-d)[:8]:
        xx=xs.copy(); Emax=-1e9
        for ph in np.linspace(d[j],np.pi,25):
            xx,Ej=relax(E,grad,xx,fix=(int(j),ph)); Emax=max(Emax,Ej)
        if best is None or Emax-E0<best: best=Emax-E0
    return float(best), int((d>0.05).sum())
out={}
for a in [1.0,1.1,1.2,1.3,1.4,1.5,1.7,2.0]:
    B,w=barrier_uniform(a); out[a]=dict(B=B,width=w); print('a %.1f  B %.3f  knot spans %d links  bias %.2e'%(a,B,w,3.42e-5*np.exp(-B)),flush=True)
As=np.array(list(out)); Bs=np.array([out[a]['B'] for a in As])
W1=abs(Bs[0]-17.8)<=0.3; W2=bool(np.all(np.diff(Bs)<0))
astar=float(np.interp(12.3,Bs[::-1],As[::-1])) if Bs.min()<=12.3<=Bs.max() else None
print('W1',W1,'W2',W2,'a* (B=12.3) =',astar)
json.dump(dict(out={str(k):v for k,v in out.items()},W1=bool(W1),W2=W2,astar=astar),open('wall_results.json','w'),indent=1)
