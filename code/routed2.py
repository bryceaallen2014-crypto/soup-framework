"""v342 (see routed2_predeclared.md; method identical to v341): horizon links routed through interior Poisson grains; min-cut RT for two opposite caps."""
import json, math, numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
from flat_twocap import flatI
BIG = 10**6
def poisson(R, seed):
    g = np.random.default_rng(seed); n = g.poisson(4 / 3 * math.pi * R**3); pts = []
    while len(pts) < n:
        x = g.uniform(-R, R, size=(n, 3)); x = x[np.linalg.norm(x, axis=1) < R]; pts.extend(x.tolist())
    pts = np.array(pts[:n]); _, nb = cKDTree(pts).query(pts, k=7); E = set()
    for a, row in enumerate(nb):
        for b in row[1:]: E.add((min(a, b), max(a, b)))
    return pts, np.array(sorted(E))
def mincut(n, E, src, snk):
    s, t = n, n + 1
    rows = list(E[:, 0]) + list(E[:, 1]); cols = list(E[:, 1]) + list(E[:, 0]); cap = [1] * (2 * len(E))
    for j in np.where(src)[0]: rows.append(s); cols.append(j); cap.append(BIG)
    for j in np.where(snk)[0]: rows.append(j); cols.append(t); cap.append(BIG)
    G = csr_matrix((np.array(cap, dtype=np.int32), (rows, cols)), shape=(n + 2, n + 2)); G.sum_duplicates()
    return int(maximum_flow(G, s, t).flow_value)
fs = [0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45]
out = {}
for R in (16, 20):
    res = []
    for seed in (1, 2):
        p, E = poisson(R, 100 * R + seed); n = len(p); r = np.linalg.norm(p, axis=1); sh = r > R - 1; u = p[:, 2] / r
        Sh = mincut(n, E, sh & (u > 0), sh & (u <= 0)); row = []
        for f in fs:
            zt = 1 - 2 * f; A = sh & (u > zt); B = sh & (u < -zt); rest = sh & ~A & ~B
            SA = mincut(n, E, A, sh & ~A); SB = mincut(n, E, B, sh & ~B); SAB = mincut(n, E, A | B, rest)
            row.append((SA + SB - SAB) / Sh)
        res.append(row); print(R, seed, n, int(sh.sum()), Sh, [round(x, 3) for x in row], flush=True)
    out[R] = dict(I_over_Shalf=np.mean(res, 0).tolist())
o = out[20]['I_over_Shalf']; pred = [flatI(f) / 0.25 for f in fs]
W1 = o[fs.index(0.15)] <= 0.02
W2 = abs(o[fs.index(0.4)] / pred[fs.index(0.4)] - 1) <= 0.2 and abs(o[fs.index(0.35)] / pred[fs.index(0.35)] - 1) <= 0.3
first = next((f for f, x in zip(fs, o) if x > 0.05), None); W3 = first is not None and 0.25 <= first <= 0.30
res = dict(runs={str(k): v for k, v in out.items()}, f=fs, flat_pred=pred, W1=bool(W1), W2=bool(W2), W3=dict(first_f=first, pass_=bool(W3)),
           verdict='PASS' if W1 and W2 and W3 else 'FAIL')
import json as _j
prev = _j.load(open('routed.json'))['runs']; j40 = fs.index(0.4)
trend = {int(k): v['I_over_Shalf'][j40] for k, v in prev.items()}; trend.update({k: v['I_over_Shalf'][j40] for k, v in out.items()})
Rs = sorted(trend); A_ = np.vstack([np.ones(len(Rs)), 1 / np.array(Rs, float)]).T; ab = np.linalg.lstsq(A_, np.array([trend[r] for r in Rs]), rcond=None)[0]
res['trend_I40'] = {str(k): trend[k] for k in Rs}; res['fit_a_plus_b_over_R'] = dict(a=float(ab[0]), b=float(ab[1]), a_over_flat=float(ab[0] / pred[j40]))
json.dump(res, open('routed2.json', 'w'), indent=1); print('trend', res['trend_I40'], res['fit_a_plus_b_over_R'])
for R in out: print(R, [round(x, 3) for x in out[R]['I_over_Shalf']])
print('flat', [round(x, 3) for x in pred]); print({k: res[k] for k in ('W1', 'W2', 'W3', 'verdict')})
