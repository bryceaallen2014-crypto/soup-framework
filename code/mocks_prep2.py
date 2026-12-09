import numpy as np, json
from multiprocessing import Pool
from mocks_prep import theory, OB, OC
from cosmo import Model, sn_z
def job(a):
    to, ze, h = a
    try:
        M = Model('pipe', [h, OB, OC, to, ze])
        return theory(M).tolist() if M.ok else None
    except Exception:
        return None
if __name__ == '__main__':
    hs = np.round(np.arange(0.660, 0.7001, 0.002), 4)
    grid = [(to, ze, h) for to in np.arange(1.0, 4.01, 0.25) for ze in np.arange(0.3, 1.21, 0.1) for h in hs]
    with Pool(2) as p: res = p.map(job, grid, chunksize=8)
    np.save('theory_pipe.npy', np.array([r if r else [np.nan]*(16+len(sn_z)) for r in res]))
    json.dump([['pipe', float(t), float(z), float(h)] for t, z, h in grid], open('theory_pipe_keys.json', 'w'))
    print(len(res), sum(r is None for r in res))
