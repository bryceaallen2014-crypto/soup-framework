import json
from multiprocessing import Pool
from cosmo import *
def go(x0):
    r = minimize(lambda p: total('mvdm', p, ('bao','cmb','sn')), x0, method='Nelder-Mead', options={'xatol':1e-5,'fatol':1e-3,'maxfev':1500})
    return list(map(float, r.x)), float(r.fun)
if __name__ == '__main__':
    with Pool(2) as p: res = p.map(go, [[0.682,0.02236,0.1205,2.0,0.05],[0.68,0.02236,0.1205,2.5,0.035]])
    res.sort(key=lambda r: r[1]); print(res)
    json.dump(res, open('mv_ref.json','w'))
