import json
from multiprocessing import Pool
from cosmo import *
def go(a):
    tag, x0 = a
    if tag == 'fixed':
        fn = lambda p: total('sson', list(p[:3]) + [0.10] + list(p[3:]), ('bao','cmb','sn'))
    else:
        fn = lambda p: total('sson', p, ('bao','cmb','sn'))
    best = None
    for s in x0:
        r = minimize(fn, s, method='Nelder-Mead', options={'xatol':1e-5,'fatol':1e-3,'maxfev':2500})
        if best is None or r.fun < best.fun: best = r
    return tag, list(map(float, best.x)), float(best.fun)
if __name__ == '__main__':
    jobs = [('fixed', [[0.69,0.02234,0.1222,3,3],[0.684,0.02234,0.1222,4,3],[0.69,0.02234,0.1222,2,4]]),
            ('free', [[0.684,0.02234,0.1222,0.2,2,4],[0.69,0.02234,0.1222,0.1,3,3]])]
    with Pool(2) as p: res = p.map(go, jobs)
    for r in res: print(r)
    json.dump(res, open('ss_ref.json','w'))
