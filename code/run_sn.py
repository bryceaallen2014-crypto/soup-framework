import sys, json
import cosmo
from cosmo import *
from scipy.optimize import minimize
name = sys.argv[1]; cosmo.set_sn(name)
def fit(kind, starts):
    best = None
    for s in starts:
        r = minimize(lambda p: cosmo.total(kind, p, ('bao','cmb','sn')), s, method='Nelder-Mead', options={'xatol':1e-5,'fatol':1e-3,'maxfev':2500})
        if best is None or r.fun < best.fun: best = r
    return best
base = [0.68, 0.02236, 0.1205]
out = {}
for kind, starts in [('lcdm',[base]), ('cpl',[base+[-0.8,-0.7], base+[-0.7,-1.0]]), ('pipe',[base+[2.0,0.62], base+[3.0,0.45]])]:
    r = fit(kind, starts); M = cosmo.Model(kind, r.x)
    out[kind] = {'x': list(map(float, r.x)), 'chi2': float(r.fun), 'sn': float(M.chi2_sn()), 'bao': float(M.chi2_bao()), 'cmb': float(M.chi2_cmb())}
    print(name, kind, out[kind], flush=True)
json.dump(out, open(f'sn_{name}.json','w'), indent=1)
