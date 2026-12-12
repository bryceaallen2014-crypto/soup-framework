"""v337 (see sponge_predeclared.md): sponge-patterned horizon graph states; exact GF(3) cap entropies."""
import json, math, numpy as np
from scipy.spatial import cKDTree
rng = np.random.default_rng(337)
def rank3(M):
    M = M.copy() % 3; r = 0; rows, cols = M.shape
    for c in range(cols):
        if r == rows: break
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0: continue
        p = r + piv[0]
        if p != r: M[[r, p]] = M[[p, r]]
        if M[r, c] == 2: M[r] = (M[r] * 2) % 3            # 2*2 = 4 = 1 mod 3
        nz = np.nonzero(M[:, c])[0]; nz = nz[nz != r]
        if len(nz): M[nz] = (M[nz] - np.outer(M[nz, c], M[r])) % 3
        r += 1
    return r
def sphere(N):
    i = np.arange(N) + 0.5; z = 1 - 2 * i / N; ph = math.pi * (1 + 5**0.5) * i
    s = np.sqrt(1 - z**2); return np.stack([s * np.cos(ph), s * np.sin(ph), z], 1)   # already sorted by z descending
def weights(A):
    W = rng.integers(1, 3, size=A.shape).astype(np.int8); W = np.triu(W * A, 1); return (W + W.T).astype(np.int8)
def graph(kind, X, N):
    d0 = math.sqrt(4 * math.pi / N); D = np.linalg.norm(X[:, None] - X[None], axis=2); np.fill_diagonal(D, np.inf)
    if kind.startswith('SS'):
        a = float(kind[3:]); base = (D / d0)**-a
        lo, hi = 1e-6, 1e3
        for _ in range(60):
            c = math.sqrt(lo * hi); deg = np.minimum(1, c * base).sum(1).mean()
            lo, hi = (c, hi) if deg < 6 else (lo, c)
        P = np.minimum(1, c * base)
    elif kind == 'FP':
        cand = D < 3 * d0; P = cand * (6 / cand.sum(1).mean())
    elif kind == 'CP':
        _, nb = cKDTree(X).query(X, k=7); A6 = np.zeros((N, N), bool)
        for i, row in enumerate(nb): A6[i, row[1:]] = True
        A6 = A6 | A6.T; P = A6 * 0.35
    elif kind == 'BH':
        P = np.full((N, N), 0.5)
    U = rng.random((N, N)); A = np.triu(U < P, 1); A = A | A.T
    return weights(A), float(A.sum(1).mean())
kinds = ['SS_2', 'SS_2.5', 'SS_3', 'SS_3.5', 'FP', 'CP', 'BH']
Ns = [200, 400, 800, 1600]; fs = [0.1, 0.2, 0.3, 0.4, 0.5]
res = {}
for kd in kinds:
    res[kd] = {}
    for N in Ns:
        X = sphere(N); reps = 2 if N == 1600 else 3; S = np.zeros((reps, len(fs))); degs = []
        for r in range(reps):
            G, dg = graph(kd, X, N); degs.append(dg)
            for j, f in enumerate(fs):
                k = int(round(f * N)); S[r, j] = rank3(G[:k, k:])
        res[kd][N] = dict(S=S.mean(0).tolist(), deg=float(np.mean(degs)))
        print(kd, N, [round(x, 1) for x in S.mean(0)], round(np.mean(degs), 2), flush=True)
out = {}
f = np.array(fs)
for kd in kinds:
    s5 = np.array([res[kd][N]['S'][-1] for N in Ns]); beta = float(np.polyfit(np.log(Ns), np.log(s5), 1)[0])
    rise = float((s5[-1] / math.sqrt(Ns[-1])) / (s5[0] / math.sqrt(Ns[0])) - 1)
    S16 = np.array(res[kd][1600]['S']); par = 1600 * f * (1 - f); tent = 1600 * np.minimum(f, 1 - f)
    def rss(shape):
        a = (shape @ S16) / (shape @ shape); r = S16 - a * shape; return float(r @ r), float(a)
    rp, ap = rss(par); rt, at = rss(tent)
    if beta >= 0.85 and rt >= 2 * rp: cls = 'FLAT'
    elif beta >= 0.85 and rp >= 2 * rt: cls = 'BLACK HOLE'
    elif 0.6 < beta < 0.85 or (beta <= 0.6 and rise > 0.2): cls = 'SADDLE'
    elif beta <= 0.6 and rise <= 0.2: cls = 'SHELL'
    else: cls = 'UNCLASSIFIED'
    out[kd] = dict(beta=beta, rise_S_over_sqrtN=rise, rss_parabola=rp, rss_tent=rt, amp_parabola=ap, amp_tent=at, cls=cls,
                   S_half_by_N=dict(zip(map(str, Ns), s5.tolist())), mean_degree=res[kd][1600]['deg'])
sponges = [k for k in kinds if k != 'BH']
valid = out['BH']['cls'] == 'BLACK HOLE'
verdict = 'INVALID' if not valid else ('PASS' if any(out[k]['cls'] == 'FLAT' for k in sponges) else 'FAIL')
json.dump(dict(raw=res, classes=out, verdict=verdict), open('sponge.json', 'w'), indent=1)
for k, v in out.items(): print(k, v['cls'], round(v['beta'], 3), round(v['rise_S_over_sqrtN'], 3), round(v['rss_parabola'], 1), round(v['rss_tent'], 1))
print('VERDICT', verdict)
