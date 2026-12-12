"""v336 (see bits_predeclared.md): HC1 - scrambled qutrit sphere (B1), isotropy of grain wiring (B2), area law (B3)."""
import json, math, numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
rng = np.random.default_rng(336)
# ---------- B1
N = 12
i = np.arange(N) + 0.5; zf = 1 - 2 * i / N                      # Fibonacci sphere z (sorted descending already)
order = np.argsort(-zf)
Ss = []
for r in range(5):
    psi = rng.normal(size=3**N) + 1j * rng.normal(size=3**N); psi /= np.linalg.norm(psi)
    T = psi.reshape([3] * N).transpose(order)
    S = []
    for k in range(1, N):
        M = T.reshape(3**k, 3**(N - k)); s = np.linalg.svd(M, compute_uv=False); p = s**2; p = p[p > 1e-15]
        S.append(float(-(p * np.log(p)).sum()))
    Ss.append(S)
Sm = np.mean(Ss, 0); k = np.arange(1, N); f = k / N
flat = 4 * f * (1 - f); tent = np.minimum(k, N - k) * math.log(3)
def fit(shape):
    a = (shape @ Sm) / (shape @ shape); r = Sm - a * shape; return float(a), float(r @ r)
af, rf = fit(flat); at, rt = fit(tent)
B1 = 'PASS' if rt >= 2 * rf else ('FAIL' if rf >= 2 * rt else 'INCONCLUSIVE')
b1 = dict(S_mean=Sm.tolist(), tent=tent.tolist(), flat_amp=af, flat_rss=rf, tent_amp=at, tent_rss=rt, verdict=B1)
print('B1', b1, flush=True)
# ---------- graphs
R = 10.0
def poisson(seed):
    g = np.random.default_rng(seed); n = g.poisson(4 / 3 * math.pi * R**3)
    pts = []
    while len(pts) < n:
        x = g.uniform(-R, R, size=(n, 3)); x = x[np.linalg.norm(x, axis=1) < R]; pts.extend(x.tolist())
    pts = np.array(pts[:n]); t = cKDTree(pts); _, nb = t.query(pts, k=7)
    E = set()
    for a_, row in enumerate(nb):
        for b_ in row[1:]: E.add((min(a_, b_), max(a_, b_)))
    return pts, np.array(sorted(E))
def lattice():
    ax = np.arange(-10, 11); X = np.array(np.meshgrid(ax, ax, ax, indexing='ij')).reshape(3, -1).T
    pts = X[np.linalg.norm(X, axis=1) < R].astype(float); idx = {tuple(p.astype(int)): j for j, p in enumerate(pts)}
    E = []
    for j, p in enumerate(pts.astype(int)):
        for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            q = (p[0] + d[0], p[1] + d[1], p[2] + d[2])
            if q in idx: E.append((j, idx[q]))
    return pts, np.array(E)
BIG = 10**6
def mincut(pts, E, src_mask, snk_mask):
    n = len(pts); s, t = n, n + 1
    rows = list(E[:, 0]) + list(E[:, 1]); cols = list(E[:, 1]) + list(E[:, 0]); cap = [1] * (2 * len(E))
    for j in np.where(src_mask)[0]: rows.append(s); cols.append(j); cap.append(BIG)
    for j in np.where(snk_mask)[0]: rows.append(j); cols.append(t); cap.append(BIG)
    G = csr_matrix((np.array(cap, dtype=np.int32), (rows, cols)), shape=(n + 2, n + 2))
    G.sum_duplicates()
    return int(maximum_flow(G, s, t).flow_value)
dirs = rng.normal(size=(24, 3)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
def aniso(pts, E):
    sh = np.linalg.norm(pts, axis=1) > R - 1
    return np.array([mincut(pts, E, sh & (pts @ d > 0), sh & (pts @ d < 0)) for d in dirs])
graphs = [poisson(s) for s in (1, 2, 3)]
cP = np.mean([aniso(p, e) for p, e in graphs], 0); print('P cuts', cP, flush=True)
pl, el = lattice(); cL = aniso(pl, el); print('L cuts', cL, flush=True)
aP, aL = float(cP.max() / cP.min()), float(cL.max() / cL.min())
B2 = 'PASS' if aP <= 1.15 and aL >= 1.25 else 'FAIL'
b2 = dict(poisson_cuts=cP.tolist(), lattice_cuts=cL.tolist(), poisson_aniso=aP, lattice_aniso=aL, verdict=B2,
          poisson_nodes=[len(p) for p, _ in graphs], poisson_mean_degree=float(np.mean([2 * len(e) / len(p) for p, e in graphs])))
print('B2', aP, aL, B2, flush=True)
# ---------- B3
rs = [2, 3, 4, 5, 6]; cuts = []
for r_ in rs:
    cuts.append(float(np.mean([mincut(p, e, np.linalg.norm(p, axis=1) < r_, np.linalg.norm(p, axis=1) > R - 1) for p, e in graphs])))
pfit, lc = np.polyfit(np.log(rs), np.log(cuts), 1)
B3 = 'PASS' if 1.8 <= pfit <= 2.2 else 'FAIL'
b3 = dict(r=rs, cuts=cuts, p=float(pfit), verdict=B3, grains_inside=[float(np.mean([(np.linalg.norm(p, axis=1) < r_).sum() for p, _ in graphs])) for r_ in rs])
print('B3', b3, flush=True)
json.dump(dict(B1=b1, B2=b2, B3=b3), open('bits.json', 'w'), indent=1)
