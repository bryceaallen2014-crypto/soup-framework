import numpy as np, json
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
from cosmo import *
def prof(a):
    kind, pars = a
    r = minimize_scalar(lambda h: total(kind, [h, 0.02234, 0.1222] + list(pars), ('bao','cmb','sn')), bounds=(0.62, 0.76), method='bounded', options={'xatol': 5e-4})
    return (kind, list(pars), float(r.x), float(r.fun))
if __name__ == '__main__':
    rs = [0.5, 1, 2, 3, 5, 8]; ss = [-2, -4, -6, -9, -13, -20]; ts = [0.5, 1, 2, 3]
    jobs = [(k, (r, s)) for k in ['catO0', 'cat0'] for r in rs for s in ss]
    jobs += [(k, (r, t, s)) for k in ['catO', 'cat'] for r in rs for t in ts for s in ss]
    with Pool(2) as p: res = p.map(prof, jobs, chunksize=6)
    json.dump(res, open('cat_grid.json', 'w'))
    for k in ['catO0', 'cat0', 'catO', 'cat']:
        print(k, sorted([r for r in res if r[0] == k], key=lambda r: r[3])[:3])
