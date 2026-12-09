"""v186: knotted nodal threads in a field of waves arriving from all shell directions.
Pre-registration: code/knotcount_predeclared.md
"""
import numpy as np, sys, json, warnings
warnings.filterwarnings("ignore")
for _a, _t in (("float", float), ("int", int), ("complex", complex)):
    setattr(np, _a, _t)  # pyknotid uses removed numpy aliases

N = 128            # grid points per side
NL = 8             # wavelengths per box
LAM = N / NL       # grid points per wavelength (16)

def build_field(eps, seed):
    rng = np.random.default_rng(seed)
    r = np.arange(-NL - 1, NL + 2)
    nx, ny, nz = np.meshgrid(r, r, r, indexing="ij")
    mag = np.sqrt(nx**2 + ny**2 + nz**2)
    sel = (mag > NL - 0.5) & (mag < NL + 0.5)
    ks = np.stack([nx[sel], ny[sel], nz[sel]], 1).astype(float)
    F = np.zeros((N, N, N), complex)
    for n in ks:
        kh = n / np.linalg.norm(n)
        ref = np.array([0, 0, 1.0]) if abs(kh[2]) < 0.9 else np.array([1.0, 0, 0])
        e1 = np.cross(ref, kh); e1 /= np.linalg.norm(e1)
        e2 = np.cross(kh, e1)
        sig = 1 if rng.random() < (1 + eps) / 2 else -1
        pol = (e1 + 1j * sig * e2) / np.sqrt(2)
        amp = np.exp(2j * np.pi * rng.random()) * pol[2]
        i, j, k = (int(v) % N for v in n)
        F[i, j, k] += amp
    return np.fft.ifftn(F) * N**3, len(ks)

def winding(psi, axis):
    # faces normal to `axis` at each node; corners ordered counterclockwise around +axis
    a, b = [(1, 2), (2, 0), (0, 1)][axis]
    p0 = psi
    p1 = np.roll(psi, -1, a)
    p2 = np.roll(p1, -1, b)
    p3 = np.roll(psi, -1, b)
    d = lambda u, v: np.angle(v / u)
    w = d(p0, p1) + d(p1, p2) + d(p2, p3) + d(p3, p0)
    return np.rint(w / (2 * np.pi)).astype(int)

def trace(psi):
    W = [winding(psi, ax) for ax in range(3)]
    # crossing id: (axis, i, j, k, sign)
    cells_in, cells_out = {}, {}
    for ax in range(3):
        for idx in zip(*np.nonzero(W[ax])):
            w = W[ax][idx]
            idx = tuple(int(v) for v in idx)
            lo = list(idx); lo[ax] = (lo[ax] - 1) % N; lo = tuple(lo)
            hi = idx
            for _ in range(abs(w)):
                fid = (ax,) + idx
                src, dst = (lo, hi) if w > 0 else (hi, lo)
                cells_out.setdefault(src, []).append(fid)
                cells_in.setdefault(dst, []).append(fid)
    nxt = {}
    for c, ins in cells_in.items():
        outs = cells_out.get(c, [])
        for f_in, f_out in zip(ins, outs):
            nxt.setdefault(f_in, []).append(f_out)
    def center(f):
        ax, i, j, k = f
        p = np.array([i + 0.5, j + 0.5, k + 0.5]); p[ax] = [i, j, k][ax]
        return p
    used = set(); loops = []
    for f0 in list(nxt):
        for _ in range(len(nxt[f0])):
            if (f0, _) in used: continue
            pts = [center(f0)]; f = f0; ok = False; steps = 0
            while steps < 200000:
                lst = nxt.get(f, [])
                choice = None
                for m in range(len(lst)):
                    if (f, m) not in used: choice = m; break
                if choice is None: break
                used.add((f, choice)); f = lst[choice]; steps += 1
                c = center(f); dpos = c - pts[-1]; dpos -= N * np.rint(dpos / N)
                pts.append(pts[-1] + dpos)
                if f == f0: ok = True; break
            if ok:
                P = np.array(pts[:-1]); gap = pts[-1] - pts[0]
                loops.append((P, np.linalg.norm(gap) < 1e-6))
    return loops

def smooth(P, n=3):
    for _ in range(n):
        P = (np.roll(P, 1, 0) + 2 * P + np.roll(P, -1, 0)) / 4
    return P

def writhe(P):
    T = np.roll(P, -1, 0) - P; M = P + T / 2
    R = M[:, None, :] - M[None, :, :]
    d = np.linalg.norm(R, axis=2); np.fill_diagonal(d, np.inf)
    cr = np.cross(T[:, None, :], T[None, :, :])
    return np.sum(np.einsum("ijk,ijk->ij", cr, R) / d**3) / (4 * np.pi)

def knot_det(P):
    from pyknotid.spacecurves import Knot
    k = Knot(P, verbose=False)
    if len(P) > 400: k.octree_simplify(runs=2, plot=False)
    return int(round(abs(k.determinant())))

def run(eps, seed):
    psi, nk = build_field(eps, seed)
    loops = trace(psi)
    closed = [P for P, c in loops if c and len(P) >= 8]
    res = []
    for P in closed:
        Ps = smooth(P)
        rg = np.sqrt(((Ps - Ps.mean(0))**2).sum(1).mean()) / LAM
        wr = writhe(Ps[:: max(1, len(Ps) // 1500)])
        det = knot_det(Ps) if len(Ps) <= 6000 else -1
        res.append(dict(n=len(P), rg=rg, wr=wr, det=det))
    return dict(eps=eps, seed=seed, nwaves=nk, nloops=len(loops), nclosed=len(closed), loops=res)

if __name__ == "__main__":
    eps, seed = float(sys.argv[1]), int(sys.argv[2])
    out = run(eps, seed)
    json.dump(out, open(f"code/knotcount_out/e{eps:+.0f}_s{seed}.json", "w"))
    dets = [l["det"] for l in out["loops"]]
    print(eps, seed, out["nwaves"], out["nloops"], out["nclosed"],
          "knotted(det>1):", sum(d > 1 for d in dets), "skipped:", sum(d < 0 for d in dets))
