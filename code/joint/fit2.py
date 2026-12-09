import sys, json, numpy as np, warnings, pybobyqa
warnings.filterwarnings('ignore')
import joint as J
kind, cat, start, maxfun = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
J.set_catalogue(cat)
tag = f'{kind}_{cat}_{start}'
src = json.load(open(sys.argv[5])) if len(sys.argv) > 5 else json.load(open('results_step1.json'))
x0 = np.array(src[start]['x'])
sg = np.array([0.006, 0.00015, 0.0012, 0.004, 0.014, 0.007, 0.0025] + {'lcdm': [], 'pipe': [0.4, 0.15], 'flag': [2.0, 0.25, 1.0]}[kind])
lo = np.array([0.6, 0.019, 0.10, 0.92, 2.9, 0.02, 0.98] + {'lcdm': [], 'pipe': [0.3, 0.1], 'flag': [0.3, 0.0, 0.3]}[kind])
hi = np.array([0.76, 0.025, 0.14, 1.0, 3.2, 0.10, 1.02] + {'lcdm': [], 'pipe': [8.0, 3.0], 'flag': [40.0, 4.0, 15.0]}[kind])
x0 = np.clip(x0, lo + 1e-9, hi - 1e-9)
log = open(f'log2_{tag}.txt', 'w'); best = [1e99, None]
def f(u):
    x = x0 + u * sg; c, _ = J.evaluate(kind, list(x))
    if c < best[0]: best[0] = c; best[1] = x.tolist(); log.write(f'{c:.3f} {json.dumps(np.round(x,6).tolist())}\n'); log.flush()
    return c
r = pybobyqa.solve(f, np.zeros(len(x0)), bounds=((lo - x0) / sg, (hi - x0) / sg), rhobeg=1.0, rhoend=2e-3, maxfun=maxfun,
                   scaling_within_bounds=False, user_params={'restarts.use_restarts': True})
print('DONE', tag, best[0], flush=True)
