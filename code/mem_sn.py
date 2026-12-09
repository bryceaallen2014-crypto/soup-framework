import sys, json, numpy as np, cosmo, membrane
from scipy.optimize import minimize
name=sys.argv[1]; cosmo.set_sn(name)
base=[0.6799,0.02233,0.1222]
best=None
for s in [[3.23,0.48,1.91],[1.0,1.0,3.0],[5.0,0.3,1.2]]:
    r=minimize(membrane.chi,base+s,args=('mem',),method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-2,'maxiter':1200})
    if best is None or r.fun<best.fun: best=r
m=membrane.Mem(best.x,'mem'); zz=np.linspace(0,3,301); y=m.s.sol(np.log(1/(1+zz)))[0]/m.ODE; i=np.argmax(y)
out=dict(cat=name,chi2=best.fun,x=list(best.x),peak=float(y[i]),zpeak=float(zz[i]),de_z2=float(np.interp(2,zz,y)))
json.dump(out,open('mem_sn_%s.json'%name,'w')); print(json.dumps(out),flush=True)
