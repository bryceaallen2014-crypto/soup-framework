import numpy as np, json
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
from cosmo import *
OB, OC = 0.02234, 0.1222
def prof(args):
    al, be, zon = args
    r = minimize_scalar(lambda h: total('sson', [h, OB, OC, al, be, zon], ('bao','cmb','sn')), bounds=(0.64, 0.72), method='bounded', options={'xatol': 3e-4})
    return (al, be, zon, float(r.x), float(r.fun))
if __name__ == '__main__':
    jobs = [(0.10, be, zon) for be in [1, 2, 3, 4, 5, 6.5, 8, 10, 13, 16] for zon in [1, 1.5, 2, 2.5, 3, 4, 5, 6, 8]]
    jobs += [(al, be, zon) for al in [0.05, 0.2, 0.3] for be in [2, 4, 6.5, 10] for zon in [1.5, 2.5, 4, 6]]
    with Pool(2) as p: res = p.map(prof, jobs, chunksize=4)
    json.dump(res, open('ss_grid.json', 'w'))
    for al in [0.05, 0.10, 0.2, 0.3]:
        rr = sorted([r for r in res if r[0] == al], key=lambda r: r[4])[:3]
        print(al, rr)
