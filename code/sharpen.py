"""v340 (see sharpen_predeclared.md): m qutrits per site, random m x m GF(3) link blocks on the SS_2 sponge."""
import json, math, numpy as np
import twocap_lib as T
from flat_twocap import flatI
rng = np.random.default_rng(340)
def sponge_m(X, N, m):
    d0 = math.sqrt(4 * math.pi / N); D = np.sqrt(np.clip(2 - 2 * X @ X.T, 1e-30, None)); np.fill_diagonal(D, np.inf)
    base = (D / d0)**-2.0; lo, hi = 1e-6, 1e3
    for _ in range(60):
        c = math.sqrt(lo * hi); deg = np.minimum(1, c * base).sum(1).mean(); lo, hi = (c, hi) if deg < 6 else (lo, c)
    A = np.triu(rng.random((N, N)) < np.minimum(1, c * base), 1)
    G = np.zeros((N * m, N * m), np.int8)
    ii, jj = np.nonzero(A)
    for i, j in zip(ii, jj):
        B = rng.integers(0, 3, size=(m, m)).astype(np.int8)
        G[i * m:(i + 1) * m, j * m:(j + 1) * m] = B; G[j * m:(j + 1) * m, i * m:(i + 1) * m] = B.T
    return G
fs = [0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45]; fc = [0.1, 0.2, 0.3, 0.4, 0.5]
out = {}
for m, N, reps in [(1, 800, 3), (2, 800, 3), (3, 800, 3), (1, 1600, 2), (2, 1600, 2)]:
    X = T.sphere(N); I = np.zeros((reps, len(fs))); C = np.zeros((reps, len(fc)))
    for r in range(reps):
        G = sponge_m(X, N, m); q = np.arange(N * m)
        for j, f in enumerate(fs):
            k = int(round(f * N)) * m; A = q[:k]; B = q[N * m - k:]; AB = np.concatenate([A, B]); rest = q[k:N * m - k]
            I[r, j] = T.rank3(G[np.ix_(A, q[k:])]) + T.rank3(G[np.ix_(B, q[:N * m - k])]) - T.rank3(G[np.ix_(AB, rest)])
        for j, f in enumerate(fc):
            k = int(round(f * N)) * m; C[r, j] = T.rank3(G[:k, k:])
        print(m, N, r, (I[r] / (m * N)).round(4).tolist(), flush=True)
    ff = np.array(fc); cm = C.mean(0) / (m * N); shp = ff * (1 - ff); kk = float((shp @ cm) / (shp @ shp))
    out[f'{m},{N}'] = dict(m=m, N=N, I_per_q=(I.mean(0) / (m * N)).tolist(), caps_per_q=cm.tolist(), k=kk)
j15, j40 = fs.index(0.15), fs.index(0.4)
a1, a3 = out['1,800'], out['3,800']
S1 = a3['I_per_q'][j15] <= 0.5 * a1['I_per_q'][j15]
pf, pb = a3['k'] * flatI(0.4), a3['k'] * 0.6; i40 = a3['I_per_q'][j40]
S2 = (pf / 1.5 <= i40 <= 1.5 * pf) and abs(i40 - pf) < abs(i40 - pb)
res = dict(runs=out, f=fs, flat=[flatI(f) for f in fs], S1=dict(pass_=bool(S1), m1=a1['I_per_q'][j15], m3=a3['I_per_q'][j15]),
           S2=dict(pass_=bool(S2), I40=i40, flat=pf, bh=pb), verdict='PASS' if S1 and S2 else 'FAIL')
json.dump(res, open('sharpen.json', 'w'), indent=1)
for kx, v in out.items(): print(kx, 'k', round(v['k'], 3), 'I/q', [round(x, 4) for x in v['I_per_q']])
print('flat', [round(flatI(f), 3) for f in fs]); print(json.dumps({x: res[x] for x in ('S1', 'S2', 'verdict')}))
