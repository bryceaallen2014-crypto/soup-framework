"""v308 (see hbdither_predeclared.md): ternary sigma-delta (error diffusion) along a serpentine path over the honeycomb cells."""
import numpy as np, json, math
ns = {}; exec(open('hbleak.py').read().split("dirs = fib(200)")[0], ns)
icosa, sph = ns['icosa'], ns['sph_tri_area']
def cells_ordered(freq):
    V, F = icosa(); A, B, C = [], [], []
    for fi, (i, j, k) in enumerate(F):
        a, b, c = V[i], V[j], V[k]
        P = lambda u, v: (a * (freq - u - v) + b * u + c * v) / freq
        for u in range(freq):
            row = []
            for v in range(freq - u):
                row.append((P(u, v), P(u + 1, v), P(u, v + 1)))
                if u + v < freq - 1: row.append((P(u + 1, v), P(u + 1, v + 1), P(u, v + 1)))
            if (u + fi) % 2: row = row[::-1]
            for t in row: A.append(t[0]); B.append(t[1]); C.append(t[2])
    A, B, C = [np.array(x) / np.linalg.norm(x, axis=1)[:, None] for x in (A, B, C)]
    y = A + B + C; y /= np.linalg.norm(y, axis=1)[:, None]
    return y, sph(A, B, C)
def sigma_delta(v):
    q = np.empty_like(v); e = 0.0
    for i, x in enumerate(v):
        t = x + e; qi = 1.0 if t > 0.5 else (-1.0 if t < -0.5 else 0.0); q[i] = qi; e = t - qi
    return q
rng = np.random.default_rng(307)       # same interior points as v307
X = rng.normal(size=(50, 3)); X *= (0.5 * rng.random(50) ** (1 / 3) / np.linalg.norm(X, axis=1))[:, None]
v307 = json.load(open('hbtrit.json'))
kR = 10.0; rows = {}
for f in (8, 16, 32, 64):
    y, w = cells_ordered(f); N = len(y); a = math.sqrt(4 * math.pi / (2 * N))
    errs = []
    for rep in range(4):                       # 4 field directions
        n = rng.normal(size=3); n /= np.linalg.norm(n)
        phi = np.cos(kR * y @ n); dk = -(y @ n) * np.sin(kR * y @ n)
        d = y[None] - X[:, None]; r = np.linalg.norm(d, axis=2)
        G = np.exp(1j * kR * r) / (4 * np.pi * r); rn = np.einsum('ijk,jk->ij', d, y) / r; dG = G * (1j * kR - 1 / r) * rn
        rec = (G * w) @ (kR * sigma_delta(dk)) - (dG * w) @ sigma_delta(phi)
        errs.append(np.sqrt(np.mean(np.abs(rec - np.cos(kR * X @ n)) ** 2)))
    rows[f] = dict(N=N, ka=kR * a, sigma=float(np.mean(errs)), sigma_v307=v307['rows'][str(f)]['sigma'])
    print(f, rows[f], flush=True)
ka = np.array([rows[f]['ka'] for f in rows]); sg = np.array([rows[f]['sigma'] for f in rows])
p, lc = np.polyfit(np.log(ka), np.log(sg), 1); c = math.exp(lc)
Ecell = 1.2209e19 / 2.096
D0 = all(rows[f]['sigma'] < rows[f]['sigma_v307'] for f in rows)
EN = Ecell / c ** (1 / p); D1 = EN > 3.4e19
dv30 = c * (30 / Ecell) ** p; line30 = 30 / 3.4e19; D2 = dv30 < line30
dv30_v307 = v307['c_N'] * (30 / Ecell) ** v307['p']
out = dict(rows=rows, p=float(p), c=c, D0=bool(D0), E_N_GeV=EN, D1=bool(D1), dv_30GeV=dv30, foam_line_30GeV=line30, D2=bool(D2),
           v307_dv_30GeV=dv30_v307, reduction_at_f64=rows[64]['sigma_v307'] / rows[64]['sigma'],
           verdict='PASS' if (D0 and D1) else 'FAIL')
json.dump(out, open('hbdither.json', 'w'), indent=1, default=float)
print(json.dumps({k: v for k, v in out.items() if k != 'rows'}, indent=1, default=float))
