"""Derive strength/momentum: 'cH' momentum = c/H (fit h, wc, ln k, c); 'cH1' c = 1 (fit h, wc, ln k);
'cH1k<val>' c = 1 and k fixed (fit h, wc). Same fast proxy likelihood as quick3."""
import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
import quick3, drivers
from scipy.optimize import minimize
def model(kind, p):
    h, wc = p[:2]
    if kind == 'cH': return drivers.Drv('cH', [h, 0.0224, wc, np.exp(p[2]), p[3]])
    if kind == 'cH1': return drivers.Drv('cH', [h, 0.0224, wc, np.exp(p[2]), 1.0])
    return drivers.Drv('cH', [h, 0.0224, wc, float(kind[4:]), 1.0])
def chi(kind, p):
    try:
        M = model(kind, p)
        if not M.ok: return 1e9
        return M.chi2() + quick3.growth_chi2('c', M, p[0], p[1])
    except Exception: return 1e9
if __name__ == '__main__':
    kind = sys.argv[1]
    st = {'cH': [[0.683, 0.1227, np.log(k), c] for k in [2, 6, 15] for c in [0.5, 1, 2]],
          'cH1': [[0.683, 0.1227, np.log(k)] for k in [1, 3, 6, 15, 40]]}.get(kind, [[0.683, 0.1227]])
    best = None
    for s in st:
        r = minimize(lambda p: chi(kind, p), s, method='Nelder-Mead', options={'xatol': 1e-4, 'fatol': 1e-3, 'maxiter': 500})
        if best is None or r.fun < best.fun: best = r
    M = model(kind, best.x); zz = np.linspace(0, 3, 301); de = np.interp(zz, M.zg, M.de) / M.de[0]; i = int(de.argmax())
    out = dict(kind=kind, chi2=float(best.fun), x=best.x.tolist(), peak=float(de[i]), zpeak=float(zz[i]), de_z2=float(np.interp(2, zz, de)), dm=float(100 * (M.Oc0 / M.Oce - 1)))
    json.dump(out, open(f'q7_{kind}.json', 'w'), indent=1); print(json.dumps(out), flush=True)
