"""Screen the field model on the fast proxy: 'f3' Hubble friction g = 3 (fit h, wc, ln m); 'fg' g free (fit h, wc, ln m, g)."""
import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
import quick3, field
from scipy.optimize import minimize
def model(kind, p):
    return field.Fld([p[0], 0.0224, p[1], np.exp(p[2])] + ([p[3]] if kind == 'fg' else []))
def chi(kind, p):
    try:
        M = model(kind, p)
        if not M.ok: return 1e9
        return M.chi2() + quick3.growth_chi2('c', M, p[0], p[1])
    except Exception: return 1e9
if __name__ == '__main__':
    kind = sys.argv[1]
    st = {'f3': [[0.683, 0.1227, np.log(m)] for m in [1, 2, 3.5, 6, 10, 16]],
          'fg': [[0.683, 0.1227, np.log(m), g] for m in [2, 5, 10] for g in [1, 3, 8]]}[kind]
    best = None
    for s in st:
        r = minimize(lambda p: chi(kind, p), s, method='Nelder-Mead', options={'xatol': 1e-4, 'fatol': 1e-3, 'maxiter': 400})
        if best is None or r.fun < best.fun: best = r
    M = model(kind, best.x); zz = np.linspace(0, 3, 301); de = np.interp(zz, M.zg, M.de) / M.de[0]; i = int(de.argmax())
    out = dict(kind=kind, chi2=float(best.fun), x=best.x.tolist(), m=float(np.exp(best.x[2])), peak=float(de[i]), zpeak=float(zz[i]),
               de_z2=float(np.interp(2, zz, de)), dm=float(100 * (M.Oc0 / M.Oce - 1)), yout=float(M.yout), ODE=float(M.ODE))
    json.dump(out, open(f'q8_{kind}.json', 'w'), indent=1); print(json.dumps(out), flush=True)
