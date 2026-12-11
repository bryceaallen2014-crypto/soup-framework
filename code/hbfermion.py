"""v317 (see hbfermion_predeclared.md): left-handed Weyl spinor wave rebuilt from honeycomb surface data."""
import numpy as np, json, math
ns = {}; exec(open('hbdither.py').read().split("rng = np.random")[0], ns)
cells_ordered, sigma_delta = ns['cells_ordered'], ns['sigma_delta']
rng = np.random.default_rng(317)
X = rng.normal(size=(50, 3)); X *= (0.5 * rng.random(50) ** (1 / 3) / np.linalg.norm(X, axis=1))[:, None]
kR = 10.0
sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.array([[1, 0], [0, -1]], complex)
SIG = np.stack([sx, sy, sz])
def sdot(v): return np.einsum('...a,aij->...ij', v, SIG)
def left_u(n):
    w, V = np.linalg.eigh(sdot(n)); return V[:, np.argmin(w)]
def geo(y, X):
    d = X[:, None, :] - y[None, :, :]; r = np.linalg.norm(d, axis=2); rh = d / r[..., None]
    G = np.exp(1j * kR * r) / (4 * np.pi * r); a = 1j * kR - 1 / r; return G, (G * a)[..., None] * rh, d, r
def readW(y, w, psi, chir=-1):
    G, gG, _, _ = geo(y, X)
    Sk = kR * G[..., None, None] * np.eye(2) + chir * (-1) * 1j * sdot(gG)      # chir=-1: (k + i sigma.grad) G ; chir=+1: right-handed
    sn = sdot(y); v = np.einsum('jab,jb->ja', sn, psi) * w[:, None]
    return np.einsum('pjab,jb->pa', Sk, v)
def readS(y, w, psi, dpsi):
    G, gG, d, r = geo(y, X)
    rn = np.einsum('pjk,jk->pj', -d, y) / r                                   # d r / d n_y
    dG = G * (1j * kR - 1 / r) * rn
    return np.einsum('pj,ja->pa', G * w, dpsi) - np.einsum('pj,ja->pa', dG * w, psi)
def wave(n, pts): u = left_u(n); return u[None, :] * np.exp(1j * kR * pts @ n)[:, None], u
dirs = [v / np.linalg.norm(v) for v in rng.normal(size=(6, 3))]
out = {}
# fix convention c on f = 32
y, w = cells_ordered(32)
n = dirs[0]; psi, u = wave(n, y); ex, _ = wave(n, X); base = readW(y, w, psi)
cands = {'+1': 1, '-1': -1, '+i': 1j, '-i': -1j}
errs = {k: float(np.max(np.abs(c * base - ex))) for k, c in cands.items()}; ck = min(errs, key=errs.get); c = cands[ck]; out['convention_c'] = ck
def Pp(n): return (np.eye(2) + sdot(n)) / 2
cont = {}
for f in (16, 32, 64):
    y, w = cells_ordered(f); e0 = []; a1 = []; a2 = []; wrong = []
    for n in dirs:
        psi, u = wave(n, y); ex, _ = wave(n, X); dpsi = psi * (1j * kR * (y @ n))[:, None]
        rw = c * readW(y, w, psi); rs = readS(y, w, psi, dpsi)
        e0.append(np.max(np.abs(rw - ex))); a1.append(np.max(np.abs(rw @ Pp(n).T))); a2.append(np.max(np.abs(rs @ Pp(n).T)))
        wrong.append(np.max(np.abs(c * readW(y, w, psi, chir=+1) - ex)))
    cont[f] = dict(N=len(y), W_err=float(max(e0)), W_rh=float(max(a1)), S_rh=float(max(a2)), wrong_kernel_err=float(max(wrong)))
    print(f, cont[f], flush=True)
out['cont'] = cont
out['F0'] = cont[64]['W_err'] < 1e-3; out['F1'] = cont[64]['W_rh'] < 1e-3
out['F2'] = bool(cont[64]['S_rh'] < 1e-3 and cont[64]['S_rh'] < cont[16]['S_rh'])
rows = {}
for f in (8, 16, 32, 64):
    y, w = cells_ordered(f); N = len(y); a = math.sqrt(4 * math.pi / (4 * N)); e = []
    for n in dirs[:3]:
        psi, u = wave(n, y); ex, _ = wave(n, X)
        q = np.stack([sigma_delta(psi[:, 0].real) + 1j * sigma_delta(psi[:, 0].imag), sigma_delta(psi[:, 1].real) + 1j * sigma_delta(psi[:, 1].imag)], 1)
        e.append(np.sqrt(np.mean(np.abs(c * readW(y, w, q) - ex)**2)))
    rows[f] = dict(N=N, ka=kR * a, sigma=float(np.mean(e))); print(f, rows[f], flush=True)
ka = np.array([rows[f]['ka'] for f in rows]); sg = np.array([rows[f]['sigma'] for f in rows])
p, lc = np.polyfit(np.log(ka), np.log(sg), 1); cc = math.exp(lc); dv = cc * (30 / (1.2209e19 / 2.096 / 2))**p
out.update(trits=rows, p=float(p), c_noise=cc, dv_30GeV=dv, F3=bool(p >= 1.8 and dv < 8.8e-19))
json.dump(out, open('hbfermion.json', 'w'), indent=1, default=float)
print(json.dumps({k: out[k] for k in ('convention_c', 'F0', 'F1', 'F2', 'p', 'c_noise', 'dv_30GeV', 'F3')}, indent=1, default=float))
