"""v339 (see shortcut_predeclared.md): is v338's residual sharing carried by direct cap-to-cap links?"""
import json, math, numpy as np
import twocap_lib as T
from flat_twocap import flatI
fs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45]
out = {}
for N in (800, 1600, 3200):
    X = T.sphere(N); reps = 2 if N == 3200 else 3; I = np.zeros((reps, 9)); Ic = np.zeros((reps, 9)); Xr = np.zeros((reps, 9)); L = np.zeros((reps, 9))
    for r in range(reps):
        G = T.ss2(X, N); idx = np.arange(N)
        for j, f in enumerate(fs):
            k = int(round(f * N)); A = idx[:k]; B = idx[N - k:]; AB = np.concatenate([A, B]); rest = idx[k:N - k]
            def mi(G_):
                return T.rank3(G_[np.ix_(A, idx[k:])]) + T.rank3(G_[np.ix_(B, idx[:N - k])]) - T.rank3(G_[np.ix_(AB, rest)])
            I[r, j] = mi(G); Gc = G.copy(); Gc[np.ix_(A, B)] = 0; Gc[np.ix_(B, A)] = 0; Ic[r, j] = mi(Gc)
            Xr[r, j] = 2 * T.rank3(G[np.ix_(A, B)]); L[r, j] = int((G[np.ix_(A, B)] != 0).sum())
        print(N, r, I[r].tolist(), Ic[r].tolist(), Xr[r].tolist(), flush=True)
    out[N] = dict(I_over_N=(I.mean(0) / N).tolist(), Icut_over_N=(Ic.mean(0) / N).tolist(), X_over_N=(Xr.mean(0) / N).tolist(), links_AB=L.mean(0).tolist())
o = out[3200]; j15 = fs.index(0.15)
D1 = o['Icut_over_N'][j15] <= 0.002 and o['Icut_over_N'][j15] <= 0.2 * o['I_over_N'][j15]
D2l = []
for f in (0.1, 0.15, 0.2):
    j = fs.index(f); diff = o['I_over_N'][j] - o['Icut_over_N'][j]; D2l.append(dict(f=f, X=o['X_over_N'][j], diff=diff, ok=bool(diff > 0 and abs(o['X_over_N'][j] - diff) <= 0.25 * diff)))
D2 = all(x['ok'] for x in D2l)
res = dict(by_N={str(k): v for k, v in out.items()}, f=fs, flat_over_N=[1.024 * flatI(f) for f in fs], D1=dict(pass_=bool(D1), Icut15=o['Icut_over_N'][j15], I15=o['I_over_N'][j15]), D2=dict(pass_=bool(D2), rows=D2l))
json.dump(res, open('shortcut.json', 'w'), indent=1)
print(json.dumps({k: res[k] for k in ('D1', 'D2')}, indent=1))
for N in out: print(N, 'I', [round(x, 4) for x in out[N]['I_over_N']], '\n   cut', [round(x, 4) for x in out[N]['Icut_over_N']], '\n   X', [round(x, 4) for x in out[N]['X_over_N']])
print('flat', [round(x, 3) for x in res['flat_over_N']])
