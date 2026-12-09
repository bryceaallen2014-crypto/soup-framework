import sys, json, numpy as np, cosmo, shadow
from scipy.optimize import minimize
cat=sys.argv[1]; cosmo.set_sn(cat)
best=None
for st in [[7.03,1.04,3.98],[4.0,1.4,2.0],[10.0,0.8,5.0]]:
    r=minimize(shadow.chi,[0.6801,0.0223,0.1221]+st,method='Nelder-Mead',options={'xatol':1e-4,'fatol':1e-2,'maxiter':900})
    if best is None or r.fun<best.fun: best=r
m=shadow.Shadow(best.x); zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
print(json.dumps(dict(cat=cat,chi2=best.fun,x=list(best.x),dm_change_pct=100*(m.Oc0/m.Oce-1),peak=float(de[i]),zpeak=float(zz[i]),de_z2=float(np.interp(2,zz,de)))),flush=True)
