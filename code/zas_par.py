"""v220 runner: identical draws to ever2_run.py (seed 1, 4000 histories, same rng order); evaluation and the top-10 refits split across
processes only. See zas_predeclared.md"""
import numpy as np, json, sys
from multiprocessing import Pool
from scipy.optimize import minimize
import ever2
ALPHA, MU, N, SEED = 0.8824, 0.9804, 4000, 1
use = ('bao', 'cmb', 'sn')
def chi(G, wb, wc):
    try:
        m = ever2.EP2(G, wb, wc); return (m.chi2(use), m) if m.ok else (1e10, None)
    except Exception: return 1e10, None
def raw(G): return chi(G, 0.02248, 0.12)[0]
def refit(G):
    r = minimize(lambda p: chi(G, *p)[0], [0.02248, 0.12], method='Nelder-Mead', options={'xatol': 1e-6, 'fatol': 1e-3, 'maxiter': 100})
    c2, m = chi(G, *r.x)
    if m is None: return None
    zz = np.exp(-ever2.X)-1; Od = np.tanh(G)
    return dict(chi2=c2, h=m.h, wb=r.x[0], wc=r.x[1], bao=m.chi2_bao(), cmb=m.chi2_cmb(), sn=m.chi2_sn(),
                Ode_z=[float(np.interp(z, zz[::-1], Od[::-1])) for z in [0, 0.5, 1, 2, 5, 1100, 1e5, 1e8]])
if __name__ == "__main__":
    rng = np.random.default_rng(SEED); L = ever2.chol(ALPHA, MU)
    Gs = [L @ rng.normal(size=len(ever2.X)) for _ in range(N)]
    with Pool() as p:
        r = p.map(raw, Gs, chunksize=20)
        order = np.argsort(r)
        best = [b for b in p.map(refit, [Gs[i] for i in order[:10]]) if b]
    best.sort(key=lambda d: d['chi2'])
    rr = np.array(r)
    out = dict(alpha=ALPHA, mu=MU, N=N, valid=int((rr < 1e9).sum()), raw_pct=[float(np.percentile(rr[rr < 1e9], q)) for q in (1, 5, 50)], best=best)
    json.dump(out, open('zas_result.json', 'w'), indent=1)
    print('valid', out['valid'], 'raw pct', np.round(out['raw_pct'], 1))
    for b in best[:5]: print(' chi2 %.1f bao %.1f cmb %.1f sn %.1f h %.3f' % (b['chi2'], b['bao'], b['cmb'], b['sn'], b['h']), np.round(b['Ode_z'], 2))
