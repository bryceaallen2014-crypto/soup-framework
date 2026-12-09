import sys, json
from cosmo import *
from multiprocessing import Pool
def go(a):
    kind, x0 = a
    r = minimize(lambda p: total(kind, p, ('bao','cmb','sn')), x0, method='Nelder-Mead',
                 options={'xatol':1e-5,'fatol':1e-3,'maxfev':1500})
    M = Model(kind, r.x)
    return kind, list(map(float, r.x)), float(r.fun), float(M.chi2_bao()), float(M.chi2_cmb()), float(M.chi2_sn()), float(M.R_inf/M.ODE)
if __name__=='__main__':
    with Pool(2) as p:
        res = p.map(go, [('hub1',[0.666,0.02234,0.122,9.25]), ('hub2',[0.686,0.02234,0.122,10.5,6.0])])
    for r in res: print(r)
    json.dump(res, open('refine.json','w'))
