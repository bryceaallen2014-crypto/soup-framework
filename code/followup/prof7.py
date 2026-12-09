import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
import quick3
from scipy.optimize import minimize
taus = [float(t) for t in sys.argv[1:]]; out = []
for t in taus:
    best = None
    for lk in [0.5, 1.75, 3.0]:
        r = minimize(lambda p: quick3.chi('c', [p[0], p[1], p[2], t]), [0.683, 0.1227, lk], method='Nelder-Mead', options={'xatol': 1e-4, 'fatol': 1e-3, 'maxiter': 300})
        if best is None or r.fun < best.fun: best = r
    out.append(dict(tau=t, chi2=float(best.fun), k=float(np.exp(best.x[2])), h=float(best.x[0]), wc=float(best.x[1]))); print(json.dumps(out[-1]), flush=True)
json.dump(out, open('prof7_%s.json' % sys.argv[1], 'w'))
