import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
import quick3
from scipy.optimize import minimize
T = 2.81; mode = sys.argv[1]; out = []
if mode == 'cand':   # pre-declared candidate: k = omega_c / omega_b (omega_b fixed 0.0224 in the proxy)
    f = lambda p: quick3.chi('c', [p[0], p[1], np.log(p[1] / 0.0224), T])
    r = minimize(f, [0.686, 0.1227], method='Nelder-Mead', options={'xatol': 1e-6, 'fatol': 1e-5, 'maxiter': 400})
    out.append(dict(rule='k = wc/wb', chi2=float(r.fun), x=r.x.tolist(), k=float(r.x[1] / 0.0224)))
else:
    for k in [float(a) for a in sys.argv[2:]]:
        r = minimize(lambda p: quick3.chi('c', [p[0], p[1], np.log(k), T]), [0.686, 0.1227], method='Nelder-Mead', options={'xatol': 1e-6, 'fatol': 1e-5, 'maxiter': 300})
        out.append(dict(k=k, chi2=float(r.fun), x=r.x.tolist()))
        print(json.dumps(out[-1]), flush=True)
json.dump(out, open(f'kprof_{mode}.json', 'w')); print(json.dumps(out), flush=True)
