import sys, json, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, time
from scipy.integrate import solve_bvp
N, L = int(sys.argv[1]), float(sys.argv[2]); mu = 1.0
h = 2 * L / N; ax = (np.arange(N) - (N - 1) / 2) * h          # cell-centred: no site at the origin
X, Y, Z = np.meshgrid(ax, ax, ax, indexing='ij'); R = np.sqrt(X**2 + Y**2 + Z**2)
x = np.geomspace(1e-4, 30, 4000)
s = solve_bvp(lambda x, y: np.vstack([y[1], y[0] * (y[0]**2 - 1) / x**2 + y[0]]), lambda a, b: np.array([a[0] - 1, b[0]]),
              x, np.vstack([np.exp(-x) * (1 + x), -x * np.exp(-x)]), tol=1e-8, max_nodes=200000)
K = np.interp(R, x, s.sol(x)[0], right=0.0)
tau = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
idx = np.arange(N**3).reshape(N, N, N)
def su2(a):  # exp(i a.tau/2) for arrays of 3-vectors a (...,3)
    th = np.linalg.norm(a, axis=-1); nh = a / np.where(th > 0, th, 1)[..., None]
    c, s_ = np.cos(th / 2), np.sin(th / 2)
    U = c[..., None, None] * np.eye(2) + 1j * s_[..., None, None] * sum(nh[..., k, None, None] * tau[k] for k in range(3))
    return U
def build(throat, lam):
    rows, cols, vals = [], [], []
    def add(i, j, B):
        for a in range(2):
            for b in range(2): rows.append(2 * i + a); cols.append(2 * j + b); vals.append(B[..., a, b])
    if throat:
        nx, ny, nz = X / R, Y / R, Z / R; f = (1 - K) / R**2
    for d in range(3):
        sl_a = [slice(None)] * 3; sl_b = [slice(None)] * 3; sl_a[d] = slice(0, N - 1); sl_b[d] = slice(1, N)
        i, j = idx[tuple(sl_a)].ravel(), idx[tuple(sl_b)].ravel()
        if throat:  # link field at midpoint: A^a_d = eps_{a d k} x_k f
            P = [((X, Y, Z)[c][tuple(sl_a)] + (X, Y, Z)[c][tuple(sl_b)]) / 2 for c in range(3)]
            Rm = np.sqrt(P[0]**2 + P[1]**2 + P[2]**2); fm = (1 - np.interp(Rm, x, s.sol(x)[0], right=0.0)) / Rm**2
            A = np.zeros(P[0].shape + (3,))
            for a in range(3):
                for k in range(3):
                    e = np.zeros((3, 3, 3)); e[0, 1, 2] = e[1, 2, 0] = e[2, 0, 1] = 1; e[0, 2, 1] = e[2, 1, 0] = e[1, 0, 2] = -1
                    if e[a, d, k]: A[..., a] += e[a, d, k] * P[k] * fm
            U = su2(A.reshape(-1, 3) * h)
        else: U = np.broadcast_to(np.eye(2, dtype=complex), (len(i), 2, 2))
        add(i, j, -U / h**2); add(j, i, -np.conj(np.transpose(U, (0, 2, 1))) / h**2)
    i = idx.ravel()
    if throat: nv = np.stack([X / R, Y / R, Z / R], -1).reshape(-1, 3)
    else: nv = np.tile([0, 0, 1.0], (N**3, 1))
    D = (6 / h**2 + mu**2) * np.eye(2) + lam * sum(nv[:, k, None, None] * tau[k] for k in range(3))
    add(i, i, D)
    r = np.concatenate([np.atleast_1d(np.asarray(v)).ravel() for v in rows]) if False else None
    R_, C_, V_ = [], [], []
    for rr, cc, vv in zip(rows, cols, vals):
        R_.append(np.broadcast_to(rr, np.shape(vv)).ravel()); C_.append(np.broadcast_to(cc, np.shape(vv)).ravel()); V_.append(np.asarray(vv).ravel())
    return sp.csr_matrix((np.concatenate(V_), (np.concatenate(R_), np.concatenate(C_))), shape=(2 * N**3, 2 * N**3))
out = dict(N=N, L=L, h=h, runs={})
for lam in [0.3, 0.6, 0.9]:
    t = time.time()
    Hv = build(False, lam); ev = np.sort(sla.eigsh(Hv, k=4, sigma=mu**2 - lam - 0.5, which='LM', return_eigenvectors=False))
    Ht = build(True, lam); et = np.sort(sla.eigsh(Ht, k=8, sigma=mu**2 - lam - 0.5, which='LM', return_eigenvectors=False))
    out['runs'][str(lam)] = dict(vacuum=ev.tolist(), throat=et.tolist(), binding=float(ev[0] - et[0]), t=time.time() - t)
    print(lam, 'vac', np.round(ev, 5), 'throat', np.round(et, 5), flush=True)
json.dump(out, open(f'binding_{N}.json', 'w'), indent=1); print('DONE')
