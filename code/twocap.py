"""v338 (see twocap_predeclared.md): two opposite caps of the SS_2 sponge horizon vs the flat-ball catenoid prediction."""
import json, math, numpy as np
from flat_twocap import flatI
rng = np.random.default_rng(338)
def rank3(M):
    M = (M % 3).astype(np.int16)
    if M.shape[0] > M.shape[1]: M = M.T.copy()
    r = 0; rows, cols = M.shape
    for c in range(cols):
        if r == rows: break
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0: continue
        p = r + piv[0]
        if p != r: M[[r, p]] = M[[p, r]]
        if M[r, c] == 2: M[r] = (M[r] * 2) % 3
        nz = np.nonzero(M[:, c])[0]; nz = nz[nz != r]
        if len(nz): M[nz] = (M[nz] - np.outer(M[nz, c], M[r])) % 3
        r += 1
    return r
def sphere(N):
    i = np.arange(N) + 0.5; z = 1 - 2 * i / N; ph = math.pi * (1 + 5**0.5) * i
    s = np.sqrt(1 - z**2); return np.stack([s * np.cos(ph), s * np.sin(ph), z], 1)
def ss2(X, N):
    d0 = math.sqrt(4 * math.pi / N); D = np.sqrt(np.clip(2 - 2 * X @ X.T, 1e-30, None)); np.fill_diagonal(D, np.inf)
    base = (D / d0)**-2.0; lo, hi = 1e-6, 1e3
    for _ in range(60):
        c = math.sqrt(lo * hi); deg = np.minimum(1, c * base).sum(1).mean(); lo, hi = (c, hi) if deg < 6 else (lo, c)
    A = np.triu(rng.random((N, N)) < np.minimum(1, c * base), 1)
    W = np.triu(rng.integers(1, 3, size=(N, N)).astype(np.int8) * A, 1); return (W + W.T).astype(np.int8)
fs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45]
out = {}
for N in (800, 1600, 3200):
    X = sphere(N); reps = 2 if N == 3200 else 3; I = np.zeros((reps, len(fs))); Shalf = []; caps = np.zeros((reps, 5))
    for r in range(reps):
        G = ss2(X, N); idx = np.arange(N)
        for j, f in enumerate(fs):
            k = int(round(f * N)); A = idx[:k]; B = idx[N - k:]; AB = np.concatenate([A, B]); rest = idx[k:N - k]
            SA = rank3(G[np.ix_(A, idx[k:])]); SB = rank3(G[np.ix_(B, idx[:N - k])]); SAB = rank3(G[np.ix_(AB, rest)])
            I[r, j] = SA + SB - SAB
        for j, f in enumerate([0.1, 0.2, 0.3, 0.4, 0.5]):
            k = int(round(f * N)); caps[r, j] = rank3(G[:k, k:])
        print(N, r, I[r].tolist(), caps[r].tolist(), flush=True)
    cm = caps.mean(0); ff = np.array([0.1, 0.2, 0.3, 0.4, 0.5]); shp = N * ff * (1 - ff); kamp = float((shp @ cm) / (shp @ shp))
    out[N] = dict(I=I.mean(0).tolist(), I_over_N=(I.mean(0) / N).tolist(), k=kamp, S_half=float(cm[-1]), caps=cm.tolist())
k32 = out[3200]['k']; Ipred = {f: k32 * flatI(f) for f in fs}
i15 = {N: out[N]['I_over_N'][fs.index(0.15)] for N in out}
M1a = i15[3200] <= 0.1 * k32 * flatI(0.4); M1b = i15[3200] <= 0.7 * i15[800]
i40 = out[3200]['I_over_N'][fs.index(0.4)]; pf = k32 * flatI(0.4); pb = k32 * 0.6
M2 = (pf / 1.5 <= i40 <= pf * 1.5) and abs(i40 - pf) < abs(i40 - pb)
L1 = math.log(out[3200]['S_half'] / out[1600]['S_half']) / math.log(2)
res = dict(by_N={str(k): v for k, v in out.items()}, f=fs, flat_pred_over_N={str(f): Ipred[f] for f in fs},
           M1=dict(I15_over_N=i15, bound=0.1 * k32 * flatI(0.4), falls30=bool(M1b), pass_=bool(M1a and M1b)),
           M2=dict(I40_over_N=i40, flat=pf, blackhole=pb, pass_=bool(M2)), L1=dict(local_beta=L1, pass_=bool(L1 >= 0.9)),
           verdict='PASS' if (M1a and M1b and M2) else 'FAIL')
json.dump(res, open('twocap.json', 'w'), indent=1)
print(json.dumps({k: res[k] for k in ('M1', 'M2', 'L1', 'verdict')}, indent=1))
for N in out: print(N, 'I/N', [round(x, 3) for x in out[N]['I_over_N']], 'k', round(out[N]['k'], 3))
print('flat', [round(Ipred[f], 3) for f in fs])
