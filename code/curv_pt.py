import numpy as np, json, sys
from scipy.optimize import minimize
import curv_core as C
f=json.load(open('fits.json'))['bao+cmb+sn']['pipe']['x']; n=len(f)
if sys.argv[-1]=='free':
    r=minimize(C.chi,list(f)+[0.0],args=('pipe',n),method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-2,'maxiter':1500}); print(json.dumps(dict(Ok='free',best=r.x[n],chi2=r.fun)))
else:
    Ok=float(sys.argv[-1]); r=minimize(lambda q: C.chi(list(q)+[Ok],'pipe',n),f,method='Nelder-Mead',options={'xatol':1e-5,'fatol':1e-2,'maxiter':1200}); print(json.dumps(dict(Ok=Ok,chi2=r.fun)))
