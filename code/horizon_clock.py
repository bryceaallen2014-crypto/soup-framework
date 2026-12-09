import json, numpy as np
from cosmo import *
from scipy.optimize import minimize
def tied(p, k=1.0):
    h, ob, oc, zeta = p
    Om = (ob + oc + 0.000645)/h**2; ODE = 1 - Om - omega_r(h)
    tau_o = k * (9.7779/h) / np.sqrt(ODE)      # clock = k / H_inf (Gyr), H_inf ~ H0 sqrt(Omega_DE)
    return total('pipe', [h, ob, oc, tau_o, zeta], ('bao','cmb','sn'))
res = {}
for k in [1.0, 0.5]:
    best = None
    for z0 in [0.3, 0.6, 1.0, 2.0]:
        r = minimize(lambda p: tied(p, k), [0.68, 0.02236, 0.1205, z0], method='Nelder-Mead', options={'xatol':1e-5,'fatol':1e-3,'maxfev':1200})
        if best is None or r.fun < best.fun: best = r
    res[k] = (list(map(float, best.x)), float(best.fun)); print(k, res[k], flush=True)
json.dump(res, open('horizon_clock.json','w'))
