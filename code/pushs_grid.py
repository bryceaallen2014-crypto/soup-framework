import numpy as np, json
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
from cosmo import *
def prof(a):
    tp, ka, sg = a
    r = minimize_scalar(lambda h: total('pushs', [h, 0.02234, 0.1222, tp, ka, sg], ('bao','cmb','sn')), bounds=(0.62, 0.76), method='bounded', options={'xatol': 5e-4})
    return (tp, ka, sg, float(r.x), float(r.fun))
if __name__ == '__main__':
    jobs = [(tp, ka, sg) for tp in [0.3, 0.8, 1.6, 3.0, 6.0] for ka in [0.05, 0.15, 0.4, 1.0, 2.5] for sg in [1.5, 2.5, 4.0, 7.0]]
    with Pool(2) as p: res = p.map(prof, jobs, chunksize=4)
    json.dump(res, open('pushs_grid.json', 'w'))
    for r in sorted(res, key=lambda r: r[4])[:8]: print(r)
