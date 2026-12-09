import json, sys
from cosmo import *

def fit(kind, starts, use):
    best = None
    for s in starts:
        r = minimize(lambda p: total(kind, p, use), s, method='Nelder-Mead',
                     options={'xatol': 1e-5, 'fatol': 1e-3, 'maxiter': 4000, 'maxfev': 6000})
        r = minimize(lambda p: total(kind, p, use), r.x, method='Nelder-Mead',
                     options={'xatol': 1e-6, 'fatol': 1e-4, 'maxiter': 4000, 'maxfev': 6000})
        if best is None or r.fun < best.fun:
            best = r
    return best

if __name__ == "__main__":
    base = [0.677, 0.02236, 0.1205]
    out = {}
    for use in [('bao', 'cmb'), ('bao', 'cmb', 'sn')]:
        key = '+'.join(use)
        res = {}
        res['lcdm'] = fit('lcdm', [base], use)
        res['cpl'] = fit('cpl', [base + [-0.8, -0.7], base + [-0.7, -1.0], base + [-1.0, 0.0]], use)
        res['pipe'] = fit('pipe', [base + [2.0, 0.64], base + [3.0, 0.4], base + [1.5, 1.0], base + [6.0, 0.3]], use)
        out[key] = {}
        for k, r in res.items():
            M = Model(k, r.x)
            d = {'x': list(map(float, r.x)), 'chi2': float(r.fun),
                 'bao': float(M.chi2_bao()), 'cmb': float(M.chi2_cmb()), 'sn': float(M.chi2_sn()), 'Om': float(M.Om)}
            if k == 'pipe':
                d['Rinf_over_ODE'] = float(M.R_inf / M.ODE); d['t0'] = float(M.t0_gyr)
            out[key][k] = d
            print(key, k, d, flush=True)
    json.dump(out, open('fits.json', 'w'), indent=1)
