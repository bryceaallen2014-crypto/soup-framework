"""Refit the soup model with the dark-matter exchange scaled by EXCH (1 = as fitted, 0.5, 0 = none). Fast likelihood,
newest DESI z=2.33 point (lyapatch). tau fixed at 3.657 Gyr and tau free."""
import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
import lyapatch, drivers, quick3
from scipy.optimize import minimize
ex = float(sys.argv[1]); drivers.EXCH = ex
const = minimize(lambda p: quick3.chi('lcdm', p), [0.68, 0.12], method='Nelder-Mead').fun
def fit(free_tau):
    best = None
    for k0 in [1.2, 1.78, 2.4, 3.0]:
        x0 = [0.68, 0.1205, k0] + ([np.log(3.66)] if free_tau else [])
        f = (lambda p: quick3.chi('c', [p[0], p[1], p[2], float(np.exp(p[3]))])) if free_tau else (lambda p: quick3.chi('c', [p[0], p[1], p[2], 3.657]))
        r = minimize(f, x0, method='Nelder-Mead', options={'xatol': 1e-5, 'fatol': 1e-4, 'maxiter': 800})
        if best is None or r.fun < best.fun: best = r
    return best
a = fit(False); b = fit(True)
out = dict(EXCH=ex, constant=float(const), tau_fixed=dict(chi2=float(a.fun), dchi2=float(a.fun - const), k=float(np.exp(a.x[2]))),
           tau_free=dict(chi2=float(b.fun), dchi2=float(b.fun - const), k=float(np.exp(b.x[2])), tau=float(np.exp(b.x[3]))))
M = quick3.model('c', [a.x[0], a.x[1], a.x[2], 3.657]); out['dm_change'] = float(M.Oc0 / M.Oce - 1) if hasattr(M, 'Oc0') else None
print(json.dumps(out), flush=True); json.dump(out, open(f'exch_{ex}.json', 'w'), indent=1)
