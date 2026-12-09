import numpy as np, json
from multiprocessing import Pool
from cosmo import *
OB, OC = 0.02248, 0.12010
def theory(M):
    rd = M.rd(); th = []
    for z, q in zip(bao.z, bao.q):
        DM = M.chi(z); DH = C / (100 * M.h * M.Ei(z))
        th.append({'DM_over_rs': DM, 'DH_over_rs': DH, 'DV_over_rs': (z*DM**2*DH)**(1/3)}[q] / rd)
    ob, om = M.ob, M.ob + M.oc
    g1 = 0.0783*ob**-0.238/(1+39.5*ob**0.763); g2 = 0.560/(1+21.1*ob**1.81)
    zs = 1048*(1+0.00124*ob**-0.738)*(1+g1*om**g2); og = 2.469e-5; H0 = 100*M.h
    f = lambda a: 1/(a**2*H0*np.sqrt(M.Or/a**4+M.Om/a**3+M.ODE_early(a))*np.sqrt(3*(1+3*ob/(4*og)*a)))
    rs = C*quad(f, 1e-8, 1/(1+zs), limit=200)[0]; DMs = M.chi(zs)
    cmb = [np.sqrt(M.Om)*H0*DMs/C, np.pi*DMs/rs, ob]
    mu = 5*np.log10((1+sn_zhel)*M.chi(sn_z)) + 25
    return np.concatenate([th, cmb, mu])
def job(a):
    kind, m, h = a
    p = [h, OB, OC] + ([m] if kind == 'hub1' else [])
    try:
        M = Model(kind, p)
        return (kind, m, h, theory(M).tolist() if M.ok else None)
    except Exception:
        return (kind, m, h, None)
if __name__ == '__main__':
    hs = np.round(np.arange(0.660, 0.7001, 0.002), 4)
    jobs = [('lcdm', 0, h) for h in hs] + [('hub1', m, h) for m in np.arange(5, 40.01, 0.25) for h in hs]
    with Pool(2) as p: res = p.map(job, jobs, chunksize=8)
    np.save('theory.npy', np.array([r[3] if r[3] else [np.nan]*(13+3+len(sn_z)) for r in res]))
    json.dump([[r[0], float(r[1]), float(r[2])] for r in res], open('theory_keys.json', 'w'))
    print(len(res), sum(r[3] is None for r in res))
