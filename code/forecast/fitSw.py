"""Full-likelihood fit of the halo-shielded model (gravity shift only for uncollapsed matter), newest DESI z=2.33 point."""
import json, numpy as np, warnings, pybobyqa
warnings.filterwarnings('ignore')
import lyapatch, step3, drivers, joint as J
from scipy.special import erfc
FC0 = float(erfc(1.686 / (np.sqrt(2) * drivers.SIG8M))); _bg = J.bg_funcs
def bg_shielded(kind, M, h, wb, wc):
    f = _bg(kind, M, h, wb, wc)
    if not (kind == 'flag' or kind.startswith('drv_')): return f
    xs, S = drivers.drive_table('c', M.Om, M.Or); Oce = wc / h**2
    def g(a):
        b = list(f(a)); fc = FC0 * np.interp(np.log(a), xs, S)
        b[1] = Oce / a**3 + (b[1] - Oce / a**3) * (1 - fc); return tuple(b)
    return g
J.bg_funcs = bg_shielded
J.set_catalogue('pantheon+'); T = 3.657
x0 = np.array(json.loads(open('logLy_soup_new.txt').read().strip().split('\n')[-1].split(' ', 1)[1])); x0[7] = 6.5
sg = np.array([0.006, 0.00015, 0.0012, 0.004, 0.014, 0.007, 0.0025, 1.5]); lo = np.array([0.6, 0.019, 0.10, 0.92, 2.9, 0.02, 0.98, 0.01]); hi = np.array([0.76, 0.025, 0.14, 1.0, 3.2, 0.10, 1.02, 3000])
log = open('logSw.txt', 'w'); best = [1e99]
def f(u):
    x = x0 + u * sg; c, _ = J.evaluate('drv_c', list(x) + [T])
    if c < best[0]: best[0] = c; log.write(f'{c:.3f} {json.dumps(np.round(x,6).tolist())}\n'); log.flush()
    return c
pybobyqa.solve(f, np.zeros(8), bounds=((lo - x0) / sg, (hi - x0) / sg), rhobeg=1.0, rhoend=2e-3, maxfun=220, scaling_within_bounds=False)
json.dump(dict(chi2=best[0], constant_new=2418.780, dchi2=best[0] - 2418.780), open('fullSw.json', 'w'), indent=1)
print('DONE', best[0], best[0] - 2418.780, flush=True)
