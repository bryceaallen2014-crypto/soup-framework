import sys, json, numpy as np, warnings, pybobyqa
warnings.filterwarnings('ignore')
mode, data, maxfun = sys.argv[1], sys.argv[2], int(sys.argv[3])   # mode: lcdm | soup ; data: old | new
if data == 'new': import lyapatch
import step3, joint as J
J.set_catalogue('pantheon+'); T = 3.657
last = lambda f: json.loads(open(f).read().strip().split('\n')[-1].split(' ', 1)[1])
if mode == 'lcdm':
    x0 = np.array(last('log2_lcdm_pantheon+_lcdm.txt')); kind = 'lcdm'; extra = []
    sg = np.array([0.006, 0.00015, 0.0012, 0.004, 0.014, 0.007, 0.0025]); lo = np.array([0.6, 0.019, 0.10, 0.92, 2.9, 0.02, 0.98]); hi = np.array([0.76, 0.025, 0.14, 1.0, 3.2, 0.10, 1.02])
else:
    x0 = np.array(last('logT_2.81.txt')); x0[7] = 5.9; kind = 'drv_c'; extra = [T]
    sg = np.array([0.006, 0.00015, 0.0012, 0.004, 0.014, 0.007, 0.0025, 1.5]); lo = np.array([0.6, 0.019, 0.10, 0.92, 2.9, 0.02, 0.98, 0.01]); hi = np.array([0.76, 0.025, 0.14, 1.0, 3.2, 0.10, 1.02, 3000])
tag = f'{mode}_{data}'; log = open(f'logLy_{tag}.txt', 'w'); best = [1e99]
def f(u):
    x = x0 + u * sg; c, _ = J.evaluate(kind, list(x) + extra)
    if c < best[0]: best[0] = c; log.write(f'{c:.3f} {json.dumps(np.round(x,6).tolist())}\n'); log.flush()
    return c
pybobyqa.solve(f, np.zeros(len(x0)), bounds=((lo - x0) / sg, (hi - x0) / sg), rhobeg=1.0, rhoend=2e-3, maxfun=maxfun, scaling_within_bounds=False)
print('DONE', tag, best[0], flush=True)
