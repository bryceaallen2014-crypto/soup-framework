import sys, json
import cosmo
from cosmo import *
from multiprocessing import Pool
def go(s):
    r = minimize(lambda p: cosmo.total('ivac', p, ('bao','cmb','sn')), s, method='Nelder-Mead', options={'xatol':1e-5,'fatol':1e-3,'maxfev':2500})
    return list(map(float, r.x)), float(r.fun)
if __name__ == '__main__':
    starts = [[0.69,0.02236,0.1205,1.98,0.62],[0.70,0.02236,0.1205,3.0,0.5],[0.69,0.02236,0.1205,1.5,1.0],[0.68,0.02236,0.1205,5.0,0.4]]
    with Pool(2) as p: res = p.map(go, starts)
    res.sort(key=lambda r: r[1])
    for r in res: print(r)
    x = res[0][0]; M = Model('ivac', x)
    out = {'x': x, 'chi2': res[0][1], 'bao': float(M.chi2_bao()), 'cmb': float(M.chi2_cmb()), 'sn': float(M.chi2_sn()), 'Oc0': float(M.Oc0), 'Oce': float(M.Oce), 'OV0': float(M.OV0), 't0': float(M.t0_gyr)}
    print(out); json.dump(out, open('ivac.json', 'w'), indent=1)
