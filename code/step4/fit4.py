import sys, json, numpy as np, warnings, pybobyqa
warnings.filterwarnings('ignore')
import step3, joint as J, cosmo
kind, maxfun = sys.argv[1], int(sys.argv[2]); fixed = float(sys.argv[3]) if len(sys.argv) > 3 else None
J.set_catalogue('pantheon+')
if kind == 'lcdm': x0 = json.load(open('pant_best.json'))['lcdm']['x']; ex_s, ex_l, ex_h = [], [], []
else: x0 = json.load(open('det3_drv_c.json'))['x']; ex_s, ex_l, ex_h = [0.3 * x0[7], 0.8], [0.01, 0.1], [3000, 30]
x0 = list(x0) + ([] if fixed is not None else [0.08])
sg = np.array([0.006, 0.00015, 0.0012, 0.004, 0.014, 0.007, 0.0025] + ex_s + ([] if fixed is not None else [0.04]))
lo = np.array([0.6, 0.019, 0.10, 0.92, 2.9, 0.02, 0.98] + ex_l + ([] if fixed is not None else [0.0]))
hi = np.array([0.76, 0.025, 0.14, 1.0, 3.2, 0.10, 1.02] + ex_h + ([] if fixed is not None else [0.4]))
x0 = np.clip(np.array(x0), lo + 1e-9, hi - 1e-9)
tag = f'{kind}_mnu' + (f'{fixed:.3f}' if fixed is not None else 'free'); log = open(f'log4_{tag}.txt', 'w'); best = [1e99]
def f(u):
    x = x0 + u * sg; mnu = fixed if fixed is not None else x[-1]
    cosmo.WNU = mnu / 93.14; c, _ = J.evaluate(kind, list(x[:len(x) - (0 if fixed is not None else 1)]))
    if c < best[0]: best[0] = c; log.write(f'{c:.3f} {json.dumps(np.round(x,6).tolist())}\n'); log.flush()
    return c
pybobyqa.solve(f, np.zeros(len(x0)), bounds=((lo - x0) / sg, (hi - x0) / sg), rhobeg=1.0, rhoend=2e-3, maxfun=maxfun, scaling_within_bounds=False)
print('DONE', tag, best[0], flush=True)
