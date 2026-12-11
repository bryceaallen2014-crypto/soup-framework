"""v306 (see hbleak_predeclared.md): scalar wave rebuilt inside a sphere from a honeycomb of inward boundary sources."""
import numpy as np, json, math

def icosa():
    t = (1 + 5 ** 0.5) / 2
    v = np.array([[-1, t, 0], [1, t, 0], [-1, -t, 0], [1, -t, 0], [0, -1, t], [0, 1, t], [0, -1, -t], [0, 1, -t],
                  [t, 0, -1], [t, 0, 1], [-t, 0, -1], [-t, 0, 1]], float)
    f = [[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8],
         [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]]
    return v / np.linalg.norm(v, axis=1)[:, None], f

def sph_tri_area(a, b, c):
    num = abs(np.einsum('ij,ij->i', a, np.cross(b, c)))
    den = 1 + np.einsum('ij,ij->i', a, b) + np.einsum('ij,ij->i', b, c) + np.einsum('ij,ij->i', c, a)
    return 2 * np.arctan2(num, den)

def cells(freq):
    V, F = icosa(); A, B, C = [], [], []
    for (i, j, k) in F:
        a, b, c = V[i], V[j], V[k]
        P = lambda u, v: (a * (freq - u - v) + b * u + c * v) / freq
        for u in range(freq):
            for v in range(freq - u):
                A.append(P(u, v)); B.append(P(u + 1, v)); C.append(P(u, v + 1))
                if u + v < freq - 1:
                    A.append(P(u + 1, v)); B.append(P(u + 1, v + 1)); C.append(P(u, v + 1))
    A, B, C = [np.array(x) / np.linalg.norm(x, axis=1)[:, None] for x in (A, B, C)]
    y = A + B + C; y /= np.linalg.norm(y, axis=1)[:, None]          # honeycomb vertices
    w = sph_tri_area(A, B, C)
    return y, w

def rebuild(y, w, k, kvec, X):
    # phi = sum w [G dn phi - phi dn G], n = y (outward), plane wave phi = e^{i kvec.y}
    ph = np.exp(1j * y @ kvec); dph = 1j * (y @ kvec) * ph
    out = np.empty(len(X), complex)
    for s in range(0, len(X), 64):
        x = X[s:s + 64]; d = y[None, :, :] - x[:, None, :]; r = np.linalg.norm(d, axis=2)
        G = np.exp(1j * k * r) / (4 * np.pi * r)
        rn = np.einsum('ijk,jk->ij', d, y) / r                      # d r / d n_y
        dG = G * (1j * k - 1 / r) * rn
        out[s:s + 64] = ((G * dph[None, :] - ph[None, :] * dG) * w[None, :]).sum(1)
    return out

def fib(n):
    i = np.arange(n) + 0.5; z = 1 - 2 * i / n; phi = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.sqrt(1 - z * z) * np.cos(phi), np.sqrt(1 - z * z) * np.sin(phi), z], 1)

dirs = fib(200); ts = np.linspace(-0.5, 0.5, 21)
def measure(freq, kR):
    y, w = cells(freq); a = math.sqrt(4 * math.pi / len(y)); keff = []; amp = 0
    for n in dirs:
        X = ts[:, None] * n[None, :]; phi = rebuild(y, w, kR, kR * n, X)
        exact = np.exp(1j * kR * ts); amp = max(amp, float(np.max(np.abs(phi - exact))))
        p = np.unwrap(np.angle(phi)); keff.append(np.polyfit(ts, p, 1)[0])
    keff = np.array(keff) / kR
    return dict(N=len(y), a=a, ka=kR * a, A=float(keff.max() - keff.min()), D=float(keff.mean() - 1), max_err=amp)

out = {'K1_scan_kR10': {}, 'K2_scan': {}}
for f in (8, 16, 32, 64):
    out['K1_scan_kR10'][f] = r = measure(f, 10.0); print('kR10 f', f, r, flush=True)
K0 = out['K1_scan_kR10'][64]['max_err'] < 1e-3
ka = np.array([out['K1_scan_kR10'][f]['ka'] for f in (8, 16, 32, 64)])
A = np.array([out['K1_scan_kR10'][f]['A'] for f in (8, 16, 32, 64)])
p, logc = np.polyfit(np.log(ka), np.log(A), 1)
# K2: fixed ka ~ 0.25: choose f with kR a ~ 0.25 -> f = round(kR*sqrt(4pi/20)/0.25)
for kR in (5.0, 10.0, 20.0):
    f = max(2, round(kR * math.sqrt(4 * math.pi / 20) / 0.25))
    out['K2_scan'][kR] = r = measure(f, kR); print('K2 kR', kR, 'f', f, r, flush=True)
A2 = [out['K2_scan'][kR]['A'] / out['K2_scan'][kR]['ka'] ** 2 for kR in (5.0, 10.0, 20.0)]
K2 = max(A2) / min(A2) < 10
c2 = float(max(A2 + [A[-1] / ka[-1] ** 2]))
EA = 1.2209e19 / 2.096 / math.sqrt(c2)
out.update(K0=bool(K0), slope_p=float(p), K1=bool(p >= 1.9), c2_by_kR=A2, K2=bool(K2), c2_used=c2, E_A_GeV=EA, K3=bool(EA > 1.3e11))
json.dump(out, open('hbleak.json', 'w'), indent=1, default=float)
print(json.dumps({k: out[k] for k in ('K0', 'slope_p', 'K1', 'c2_by_kR', 'K2', 'c2_used', 'E_A_GeV', 'K3')}, indent=1))
