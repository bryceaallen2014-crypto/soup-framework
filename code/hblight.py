"""v316 (see hblight_predeclared.md): vector (light) wave rebuilt from tangential surface data on honeycomb cells, continuous and dithered trits."""
import numpy as np, json, math, itertools
ns = {}; exec(open('hbdither.py').read().split("rng = np.random")[0], ns)
cells_ordered, sigma_delta = ns['cells_ordered'], ns['sigma_delta']
rng = np.random.default_rng(316)
X = rng.normal(size=(50, 3)); X *= (0.5 * rng.random(50) ** (1 / 3) / np.linalg.norm(X, axis=1))[:, None]
kR = 10.0
def kernels(y, w, X):
    d = X[:, None, :] - y[None, :, :]; r = np.linalg.norm(d, axis=2); rh = d / r[..., None]
    G = np.exp(1j * kR * r) / (4 * np.pi * r); a = (1j * kR - 1 / r)
    gG = (G * a)[..., None] * rh                                  # grad_x G
    b = (a**2 + 1 / r**2)
    return G * w, gG * w[None, :, None], (G * w)[..., None, None] * ((a / r)[..., None, None] * (np.eye(3) - rh[..., :, None] * rh[..., None, :]) + b[..., None, None] * rh[..., :, None] * rh[..., None, :])
def rebuild(K, y, nE, nH, s1, s2):
    Gw, gG, Hs = K
    t1 = np.cross(gG, nE[None, :, :]).sum(1)
    t2 = np.einsum('pjab,jb->pa', Hs, nH) + kR**2 * np.einsum('pj,ja->pa', Gw, nH)
    return s1 * t1 + s2 * (1j / kR) * t2
def wave(n, e, pts):
    ph = np.exp(1j * kR * pts @ n); E = e[None, :] * ph[:, None]; H = np.cross(n, e)[None, :] * ph[:, None]; return E, H
def dirs6():
    out = []
    for v in rng.normal(size=(6, 3)):
        n = v / np.linalg.norm(v); e1 = np.cross(n, [0.3, 0.5, 0.8]); e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1); out.append((n, e1, e2))
    return out
D = dirs6(); out = {}
# continuous data: choose signs on f = 32, then L0/L1 at f = 64
y, w = cells_ordered(32); K = kernels(y, w, X)
best = None
for s1, s2 in itertools.product((1, -1), (1, -1)):
    n, e1, _ = D[0]; E, H = wave(n, e1, y); Ee, _ = wave(n, e1, X)
    err = np.max(np.abs(rebuild(K, y, np.cross(y, E), np.cross(y, H), s1, s2) - Ee))
    if best is None or err < best[0]: best = (err, s1, s2)
s1, s2 = best[1], best[2]; out['signs'] = [s1, s2]
def cont(f):
    y, w = cells_ordered(f); K = kernels(y, w, X); errs, longs = [], []
    for n, e1, e2 in D:
        for e in (e1, e2):
            E, H = wave(n, e, y); Ee, _ = wave(n, e, X); Er = rebuild(K, y, np.cross(y, E), np.cross(y, H), s1, s2)
            errs.append(np.max(np.abs(Er - Ee))); longs.append(np.max(np.abs(Er @ n)))
    return dict(N=len(y), max_err=float(max(errs)), max_longitudinal=float(max(longs)))
out['cont'] = {f: cont(f) for f in (16, 32, 64)}
print(out['signs'], out['cont'], flush=True)
out['L0'] = out['cont'][64]['max_err'] < 1e-3
out['L1'] = bool(out['cont'][64]['max_longitudinal'] < 1e-3 and out['cont'][64]['max_longitudinal'] < out['cont'][16]['max_longitudinal'])
# trits: real field Re part; 4 channels (two tangential components of n x E and n x H, in a local basis), dithered along the path
def tangent_basis(y):
    t1 = np.cross(y, [0.3, 0.5, 0.8]); t1 /= np.linalg.norm(t1, axis=1)[:, None]; t2 = np.cross(y, t1); return t1, t2
rows = {}
for f in (8, 16, 32, 64):
    y, w = cells_ordered(f); K = kernels(y, w, X); N = len(y); a = math.sqrt(4 * math.pi / (4 * N)); t1, t2 = tangent_basis(y); errs = []
    for n, e1, e2 in D[:3]:
        for e in (e1,):
            E, H = wave(n, e, y); Ee, _ = wave(n, e, X)
            nE, nH = np.cross(y, E), np.cross(y, H)
            # real and imaginary parts separately (cos and sin waves), each 4 channels -> trits
            def q(V):
                Vr = V.real; A = sigma_delta(np.einsum('ij,ij->i', Vr, t1)); B = sigma_delta(np.einsum('ij,ij->i', Vr, t2))
                Vi = V.imag; C = sigma_delta(np.einsum('ij,ij->i', Vi, t1)); Dd = sigma_delta(np.einsum('ij,ij->i', Vi, t2))
                return (A[:, None] * t1 + B[:, None] * t2) + 1j * (C[:, None] * t1 + Dd[:, None] * t2)
            Er = rebuild(K, y, q(nE), q(nH), s1, s2)
            errs.append(np.sqrt(np.mean(np.abs(Er - Ee)**2)))
    rows[f] = dict(N=N, ka=kR * a, sigma=float(np.mean(errs))); print(f, rows[f], flush=True)
ka = np.array([rows[f]['ka'] for f in rows]); sg = np.array([rows[f]['sigma'] for f in rows])
p, lc = np.polyfit(np.log(ka[1:]), np.log(sg[1:]), 1); c = math.exp(lc)
Ecell = 1.2209e19 / 2.096 / 2
dv30 = c * (30 / Ecell)**p
out.update(trits=rows, p=float(p), c=c, dv_30GeV=dv30, L2=bool(p >= 1.8 and dv30 < 8.8e-19), cells_per_light_cell_trits=4,
           light_cell_area_lP2=16 * math.log(3))
json.dump(out, open('hblight.json', 'w'), indent=1, default=float)
print(json.dumps({k: out[k] for k in ('signs', 'L0', 'L1', 'p', 'c', 'dv_30GeV', 'L2')}, indent=1, default=float))
