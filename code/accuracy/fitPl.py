import sys, json, numpy as np, warnings, pybobyqa
warnings.filterwarnings('ignore')
import pr4, joint as J
J.set_catalogue('pantheon+'); x0 = np.array(json.load(open('pant_best.json'))['lcdm']['x'])
sg = np.array([0.006, 0.00015, 0.0012, 0.004, 0.014, 0.007, 0.0025]); lo = np.array([0.6, 0.019, 0.10, 0.92, 2.9, 0.02, 0.98]); hi = np.array([0.76, 0.025, 0.14, 1.0, 3.2, 0.10, 1.02])
log = open('logP_lcdm.txt', 'w'); best = [1e99]
def f(u):
    x = x0 + u * sg; c, _ = J.evaluate('lcdm', list(x))
    if c < best[0]: best[0] = c; log.write(f'{c:.3f} {json.dumps(np.round(x,6).tolist())}\n'); log.flush()
    return c
pybobyqa.solve(f, np.zeros(7), bounds=((lo - x0) / sg, (hi - x0) / sg), rhobeg=1.0, rhoend=2e-3, maxfun=int(sys.argv[1]), scaling_within_bounds=False)
print('DONE', best[0])
