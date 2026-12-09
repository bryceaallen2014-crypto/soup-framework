import sys, json, numpy as np
from scipy.optimize import minimize
import tipping
tc=float(sys.argv[1])
r=minimize(lambda q: tipping.chi([q[0],q[1],q[2],tc,q[3]]),[0.6807,0.02230,0.1226,0.6156],method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-3,'maxiter':1000})
m=tipping.Tip([r.x[0],r.x[1],r.x[2],tc,r.x[3]])
print(json.dumps(dict(tc=tc,chi2=r.fun,zeta=r.x[3],z_c=1/m.ac-1)),flush=True)
