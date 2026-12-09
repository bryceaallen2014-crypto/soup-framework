import json
from multiprocessing import Pool
from cosmo import *
def fixedF(p): return total('pngb', list(p) + [1.0], ('bao','cmb','sn'))
def freeF(p): return total('pngb', list(p), ('bao','cmb','sn'))
def go(a):
    tag, starts = a
    fn = fixedF if tag == 'F=1' else freeF
    best = None
    for s in starts:
        r = minimize(fn, s, method='Nelder-Mead', options={'xatol':1e-5,'fatol':1e-3,'maxfev':1500})
        if best is None or r.fun < best.fun: best = r
    return tag, list(map(float, best.x)), float(best.fun)
if __name__ == '__main__':
    jobs = [('F=1', [[0.68,0.02236,0.1205,0.5,0.03],[0.68,0.02236,0.1205,0.3,-0.03],[0.68,0.02236,0.1205,0.8,0.0]]),
            ('F free', [[0.68,0.02236,0.1205,0.5,0.03,1.0],[0.68,0.02236,0.1205,0.5,0.03,0.4],[0.68,0.02236,0.1205,0.3,0.03,3.0]])]
    with Pool(2) as p: res = p.map(go, jobs)
    for r in res: print(r)
    json.dump(res, open('pngb.json','w'))
