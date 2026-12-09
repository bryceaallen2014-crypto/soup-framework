import json
from multiprocessing import Pool
from cosmo import *
def go(a):
    kind, x0 = a
    r = minimize(lambda p: total(kind, p, ('bao','cmb','sn')), x0, method='Nelder-Mead', options={'xatol':1e-4,'fatol':2e-3,'maxfev':700})
    M = Model(kind, r.x)
    return kind, list(map(float, r.x)), float(r.fun), (float(M.Oc0 / M.Oce) if M.ok else None)
if __name__ == '__main__':
    jobs = [('catO0', [0.687,0.02234,0.1222,3,-4]), ('cat0', [0.689,0.02234,0.1222,3,-2]),
            ('catO', [0.68,0.02234,0.1222,2,0.3,-3]), ('cat', [0.69,0.02234,0.1222,2,0.3,-2])]
    with Pool(2) as p: res = p.map(go, jobs)
    for r in res: print(r)
    json.dump(res, open('cat_ref.json','w'))
