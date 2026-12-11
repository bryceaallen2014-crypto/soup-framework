"""v307 (see hbtrit_predeclared.md): field rebuilt from one stochastic trit per sublattice cell."""
import numpy as np, json, math, sys
sys.argv = ['x']; import importlib.util
spec = importlib.util.spec_from_file_location('hb', 'hbleak.py')
src = open('hbleak.py').read().split("dirs = fib(200)")[0]          # reuse geometry only
ns = {}; exec(src, ns); cells = ns['cells']
rng = np.random.default_rng(307)
def kernel(y, w, k, X):
    d = y[None] - X[:, None]; r = np.linalg.norm(d, axis=2)
    G = np.exp(1j * k * r) / (4 * np.pi * r); rn = np.einsum('ijk,jk->ij', d, y) / r
    dG = G * (1j * k - 1 / r) * rn
    return G * w[None], dG * w[None]          # phi(x) = sum Gw * dphi - dGw * phi
def trit(v):
    u = rng.random(v.shape); return np.where(u < np.abs(v), np.sign(v), 0.0)
X = rng.normal(size=(50, 3)); X *= (0.5 * rng.random(50) ** (1 / 3) / np.linalg.norm(X, axis=1))[:, None]
kR = 10.0; rows = {}
for f in (8, 16, 32, 64):
    y, w = cells(f); N = len(y); a = math.sqrt(4 * math.pi / (2 * N))
    n = rng.normal(size=3); n /= np.linalg.norm(n)
    phi = np.cos(kR * y @ n); dphi_k = -(y @ n) * np.sin(kR * y @ n)       # d_n phi / k
    Gw, dGw = kernel(y, w, kR, X); exact = np.cos(kR * X @ n)
    det = Gw @ (kR * dphi_k) - dGw @ phi
    errs = []
    for rep in range(4):
        tp, td = trit(phi), trit(dphi_k)
        errs.append(np.sqrt(np.mean(np.abs(Gw @ (kR * td) - dGw @ tp - exact) ** 2)))
    rows[f] = dict(N=N, a=a, ka=kR * a, sigma=float(np.mean(errs)), det_err=float(np.sqrt(np.mean(np.abs(det - exact) ** 2))))
    print(f, rows[f], flush=True)
ka = np.array([rows[f]['ka'] for f in rows]); sg = np.array([rows[f]['sigma'] for f in rows])
p, lc = np.polyfit(np.log(ka), np.log(sg), 1); cN = math.exp(lc)
T0 = 0.8 <= p <= 1.2
Ecell = 1.2209e19 / 2.096
EN = Ecell / cN ** (1 / p); T1 = EN > 3.4e19
# T2: averaging over path: dv/v_path = c_N (E/Ecell)^p * sqrt(lambda/D)
E, D = 30.0, 1.5e26; lam = 1.973e-16 * 2 * math.pi / E          # m (hbar c = 1.973e-16 GeV m)
dv_strict = cN * (E / Ecell) ** p; dv_avg = dv_strict * math.sqrt(lam / D)
EN_avg = E / (dv_avg / cN) ** (1 / p) if p > 0 else None      # effective linear scale: dv = (E/EN_avg)
EN_avg = E / dv_avg
T2 = EN_avg > 3.4e19
# capacity: Hubble radius R_H 1.37e26 m; trits on horizon = 4 pi R^2 / a^2; modes up to E in volume: (4pi/3 R^3) (E/hbar c)^3 / (6 pi^2)
lP = 1.616255e-35; aL = 2.096 * lP; RH = 1.37e26
trits = 4 * math.pi * RH ** 2 / aL ** 2
Ecap = 1.973e-16 * (trits * 6 * math.pi ** 2 / (4 * math.pi / 3 * RH ** 3)) ** (1 / 3)
out = dict(rows=rows, p=float(p), c_N=cN, T0=bool(T0), E_N_strict_GeV=EN, T1=bool(T1), dv_strict_30GeV=dv_strict,
           dv_path_averaged_30GeV=dv_avg, E_N_path_averaged_GeV=EN_avg, T2=bool(T2),
           capacity=dict(horizon_trits=trits, all_modes_filled_up_to_GeV=Ecap),
           verdict='PASS' if T1 else ('PARTIAL' if T2 else 'FAIL'))
json.dump(out, open('hbtrit.json', 'w'), indent=1, default=float)
print(json.dumps({k: v for k, v in out.items() if k != 'rows'}, indent=1, default=float))
