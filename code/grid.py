import json, sys, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
from cosmo import *
OB, OC = 0.02234, 0.1220
def prof(args):
    kind, m, gam = args
    def f(h):
        p = [h, OB, OC, m] + ([gam] if kind == 'hub2' else [])
        return total(kind, p, ('bao','cmb','sn'))
    r = minimize_scalar(f, bounds=(0.62, 0.74), method='bounded', options={'xatol': 2e-4})
    return (kind, m, gam, float(r.x), float(r.fun))
if __name__ == '__main__':
    jobs = [('hub1', m, 3.0) for m in np.arange(4, 16.01, 0.25)]
    jobs += [('hub2', m, g) for g in [1, 1.5, 2, 3, 4.5, 6, 9] for m in np.arange(4, 20.01, 0.5)]
    with Pool(2) as p:
        res = p.map(prof, jobs, chunksize=4)
    json.dump(res, open('grid.json', 'w'))
    for kind in ['hub1', 'hub2']:
        rr = sorted([r for r in res if r[0] == kind], key=lambda r: r[4])[:6]
        print(kind, rr)
