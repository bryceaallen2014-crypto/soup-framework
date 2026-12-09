import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
import quick3
from scipy.optimize import minimize
out = []
for t in [float(a) for a in sys.argv[1:]]:
    best = None
    for lk in [0.5, 1.5, 2.5]:
        r = minimize(lambda p: quick3.chi('c', [p[0], p[1], p[2], t]), [0.683, 0.1227, lk], method='Nelder-Mead', options={'xatol': 1e-5, 'fatol': 1e-4, 'maxiter': 400})
        if best is None or r.fun < best.fun: best = r
    out.append(dict(tau=t, chi2=float(best.fun), x=best.x.tolist(), k=float(np.exp(best.x[2])))); print(json.dumps(out[-1]), flush=True)
json.dump(out, open('fixtau_%s.json' % sys.argv[1], 'w'))
