import sys, numpy as np, json
from scipy.optimize import minimize
import ede_core as ede
f=float(sys.argv[1]); lzc=float(sys.argv[2])
x0=[0.6792761810448512,0.022344823202167966,0.12199040135488237,1.9825961638431757,0.6193755246364517]
g=lambda q: ede.chi([q[0],q[1],q[2],f,lzc,q[3],q[4]],'pipe')
r=minimize(g,x0,method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-2,'maxiter':350})
print(json.dumps(dict(f=f,lzc=lzc,chi2=r.fun,h=r.x[0],tau=r.x[3],zeta=r.x[4])),flush=True)
