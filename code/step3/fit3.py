import sys, json, numpy as np, warnings, pybobyqa
warnings.filterwarnings('ignore')
import step3, joint as J
kind, cat, maxfun = sys.argv[1], sys.argv[2], int(sys.argv[3]); J.set_catalogue(cat)
fl = json.load(open('pant_best.json'))['flag']['x']; q = json.load(open(f'q3_{kind[4:]}.json'))
x0 = np.array(fl[:7] + [float(np.exp(q['x'][2])), q['x'][3]])
sg = np.array([0.006, 0.00015, 0.0012, 0.004, 0.014, 0.007, 0.0025, 0.3 * x0[7], 0.8])
lo = np.array([0.6, 0.019, 0.10, 0.92, 2.9, 0.02, 0.98, 0.01, 0.1]); hi = np.array([0.76, 0.025, 0.14, 1.0, 3.2, 0.10, 1.02, 3000, 30])
tag = f'{kind}_{cat}'; log = open(f'log3_{tag}.txt', 'w'); best = [1e99]
def f(u):
    x = x0 + u * sg; c, _ = J.evaluate(kind, list(x))
    if c < best[0]: best[0] = c; log.write(f'{c:.3f} {json.dumps(np.round(x,6).tolist())}\n'); log.flush()
    return c
pybobyqa.solve(f, np.zeros(9), bounds=((lo - x0) / sg, (hi - x0) / sg), rhobeg=1.0, rhoend=2e-3, maxfun=maxfun, scaling_within_bounds=False)
print('DONE', tag, best[0], flush=True)
