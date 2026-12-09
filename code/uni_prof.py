import numpy as np, unified, sys
from scipy.optimize import minimize
b=float(sys.argv[1]); best=None
for th in [0.05,0.2,0.5,0.9]:
    r=minimize(lambda q: unified.chi([q[0],q[1],q[2],q[3],b],'nu'),[0.6788,0.02236,0.1212,th],method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-3,'maxiter':800})
    if best is None or r.fun<best.fun: best=r
m=unified.Uni(list(best.x)+[b],'nu')
zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0] if m.ok else None
print('beta %+.2f chi2 %.2f theta %.3f'%(b,best.fun,best.x[3]), ('DE(z=2)/today %.3f peak %.3f'%(np.interp(2,zz,de),de.max())) if m.ok else '',flush=True)
