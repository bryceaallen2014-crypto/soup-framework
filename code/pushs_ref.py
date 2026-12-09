import json
from multiprocessing import Pool
from cosmo import *
def go(s):
    r = minimize(lambda p: total('pushs', p, ('bao','cmb','sn')), s, method='Nelder-Mead', options={'xatol':1e-4,'fatol':2e-3,'maxfev':1300})
    return list(map(float, r.x)), float(r.fun)
if __name__ == '__main__':
    with Pool(2) as p: res = p.map(go, [[0.68,0.02234,0.1222,0.3,0.05,7.0],[0.68,0.02234,0.1222,0.1,0.01,12.0]])
    res.sort(key=lambda r: r[1]); print(res)
    x = res[0][0]; M = Model('pushs', x)
    out = {'x': x, 'chi2': res[0][1], 'bao': float(M.chi2_bao()), 'cmb': float(M.chi2_cmb()), 'sn': float(M.chi2_sn()), 'Oc0_over_Oce': float(M.Oc0 / M.Oce), 't0': float(M.t0_gyr), 'Gam': float(M.Gam)}
    print(out); json.dump(out, open('pushs.json','w'), indent=1)
