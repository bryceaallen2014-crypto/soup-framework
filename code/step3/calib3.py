import sys, json, numpy as np
sys.path.insert(0, '/home/claude/work')
import calib2, drivers, cosmo
from mocks_prep import theory
def job(a):
    kind, k, t, _, h, oc = a
    try:
        M = drivers.Drv('c', [h, calib2.OB, oc, k, t])
        if not M.ok: return (list(a), None)
        return (list(a), np.concatenate([theory(M), calib2.gshape('shadow', M, h, calib2.OB, oc)]).tolist())
    except Exception: return (list(a), None)
if __name__ == '__main__':
    hs = np.round(np.arange(0.664, 0.7001, 0.004), 4); ocs = [0.1195, 0.1205, 0.1215, 0.1225, 0.1235]
    jobs = [('drvc', k, t, 0, h, oc) for k in [2, 3.5, 5.7, 9, 14, 22] for t in [1.5, 2.5, 3.6, 5, 7] for h in hs for oc in ocs]
    res = [job(j) for j in jobs]
    T = np.load('cal2_theory.npy'); K = json.load(open('cal2_keys.json'))
    L = T.shape[1]; add = np.array([r[1] if r[1] else [np.nan] * L for r in res])
    np.save('cal3_theory.npy', np.vstack([T, add])); json.dump(K + [r[0] for r in res], open('cal3_keys.json', 'w'))
    print(len(res), sum(r[1] is None for r in res), flush=True)
