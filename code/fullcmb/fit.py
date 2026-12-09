import sys, json, numpy as np, warnings, pybobyqa
warnings.filterwarnings('ignore')
import fullcmb as F
kind = sys.argv[1]; s8 = len(sys.argv) > 2 and sys.argv[2] == 's8'
tag = kind + ('_s8' if s8 else '') + (sys.argv[4] if len(sys.argv) > 4 else '')
x0 = {'lcdm': [0.6736, 0.02237, 0.1200, 0.9649, 3.044, 0.0544, 1.0],
      'pipe': [0.680, 0.02237, 0.1205, 0.9649, 3.044, 0.0544, 1.0, 1.98, 0.62],
      'flag': [0.680, 0.02237, 0.1205, 0.9649, 3.044, 0.0544, 1.0, 7.03, 1.04, 3.98]}[kind]
sg = [0.006, 0.00015, 0.0012, 0.004, 0.014, 0.007, 0.0025] + {'lcdm': [], 'pipe': [0.4, 0.15], 'flag': [2.0, 0.25, 1.0]}[kind]
lo = [0.6, 0.019, 0.10, 0.92, 2.9, 0.02, 0.98] + {'lcdm': [], 'pipe': [0.3, 0.1], 'flag': [0.3, 0.0, 0.3]}[kind]
hi = [0.76, 0.025, 0.14, 1.0, 3.2, 0.10, 1.02] + {'lcdm': [], 'pipe': [8.0, 3.0], 'flag': [40.0, 4.0, 15.0]}[kind]
x0, sg, lo, hi = map(np.array, (x0, sg, lo, hi))
if len(sys.argv) > 4 and sys.argv[4] == 'B': x0[7:] = [10.0, 1.1, 5.5]
log = open(f'log_{tag}.txt', 'w'); best = [1e99, None]
def f(u):
    x = x0 + u * sg
    c, _ = F.evaluate(kind, list(x), s8prior=s8)
    if c < best[0]: best[0] = c; best[1] = x.tolist(); log.write(f'{c:.3f} {np.round(x,5).tolist()}\n'); log.flush()
    return c
r = pybobyqa.solve(f, np.zeros(len(x0)), bounds=((lo - x0) / sg, (hi - x0) / sg), rhobeg=1.0, rhoend=2e-3,
                   maxfun=int(sys.argv[3]) if len(sys.argv) > 3 else 900, scaling_within_bounds=False,
                   user_params={'restarts.use_restarts': True})
x = (x0 + r.x * sg).tolist()
tot, info = F.evaluate(kind, x, detail=True, s8prior=s8)
json.dump(dict(kind=tag, chi2=tot, x=x, nf=r.nf, info=info), open(f'res_{tag}.json', 'w'), indent=1, default=float)
print('DONE', tag, tot, x, flush=True)
