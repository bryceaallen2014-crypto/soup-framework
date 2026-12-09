import sys, json, numpy as np, cosmo, flagship
from scipy.optimize import minimize
cat=sys.argv[1]; st=[float(v) for v in sys.argv[2:4]]
if cat!='pantheon': cosmo.set_sn(cat)
r=minimize(flagship.chi,[0.6816,0.02229,0.1228]+st,method='Nelder-Mead',options={'xatol':1e-4,'fatol':1e-2,'maxiter':700})
out=dict(cat=cat,start=st,chi2=r.fun); out.update(flagship.summary(flagship.Flag(r.x),r.x)); print(json.dumps(out),flush=True)
