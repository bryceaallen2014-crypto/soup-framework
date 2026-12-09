import numpy as np, json
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
from cosmo import *
def prof(a):
    mu, b = a
    r = minimize_scalar(lambda h: total('mvdm', [h, 0.02234, 0.1222, mu, b], ('bao','cmb','sn')), bounds=(0.62, 0.76), method='bounded', options={'xatol': 5e-4})
    return (mu, b, float(r.x), float(r.fun))
if __name__ == '__main__':
    jobs = [(mu, b) for mu in [0.3, 1, 2, 3, 5, 8, 12, 20] for b in [0.0, 0.02, 0.05, 0.1, 0.2, 0.35, 0.5]]
    with Pool(2) as p: res = p.map(prof, jobs, chunksize=4)
    json.dump(res, open('mv_grid.json', 'w'))
    for r in sorted(res, key=lambda r: r[3])[:8]: print(r)
    print('beta=0 rows', [r for r in res if r[1] == 0.0][:3])
