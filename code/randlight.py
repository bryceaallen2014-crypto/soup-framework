"""v235: light (two polarisations, one speed) and quantized monopoles on a random 3D point set. See randlight_predeclared.md
Whitney (Nedelec lowest-order) edge forms on a Delaunay mesh of random points = angle-valued link variables on the grain graph."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, json, sys, time
from scipy.spatial import Delaunay

LOC = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

def make_points(n_int, rng):
    P = [rng.random((n_int, 3))]
    nf = int(round(1.2*n_int**(2/3)))
    for ax in range(3):
        for val in (0.0, 1.0):
            q = rng.random((nf, 3)); q[:, ax] = val; P.append(q)
    ne = max(2, int(round(n_int**(1/3))))
    for a in range(3):
        for b0 in (0.0, 1.0):
            for c0 in (0.0, 1.0):
                q = np.zeros((ne, 3)); q[:, a] = rng.random(ne); o = [i for i in range(3) if i != a]
                q[:, o[0]] = b0; q[:, o[1]] = c0; P.append(q)
    P.append(np.array([[i, j, k] for i in (0, 1) for j in (0, 1) for k in (0, 1)], float))
    return np.vstack(P)

def build(n_int, seed):
    """Periodic Delaunay on the unit 3-torus (v235 amendment): 27 images, keep tets with centroid in [0,1)^3, ids mod n."""
    rng = np.random.default_rng(seed)
    P = rng.random((n_int, 3))
    offs = np.array([[i, j, k] for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)], float)
    Xall = np.vstack([P + o for o in offs])
    tri = Delaunay(Xall)
    TT = tri.simplices
    cen = Xall[TT].mean(axis=1)
    sel = np.all((cen >= 0) & (cen < 1), axis=1)
    TT = TT[sel]
    Xt = Xall[TT]                                   # actual (unwrapped) coordinates per tet
    T = TT % n_int
    x0 = Xt[:, 0]; J = np.stack([Xt[:, k] - x0 for k in (1, 2, 3)], axis=1)
    vol = np.abs(np.linalg.det(J))/6
    X = P
    Jinv = np.linalg.inv(J)                                                            # columns: grad lambda_1..3
    g = np.zeros((len(T), 4, 3)); g[:, 1:, :] = np.transpose(Jinv, (0, 2, 1)); g[:, 0, :] = -g[:, 1:, :].sum(1)
    # global edges
    pairs = np.stack([np.sort(T[:, [a, b]], axis=1) for a, b in LOC], axis=1)          # (m,6,2)
    flat = pairs.reshape(-1, 2)
    edges, inv = np.unique(flat, axis=0, return_inverse=True)
    eidx = inv.reshape(len(T), 6)
    sgn = np.stack([np.where(T[:, a] < T[:, b], 1.0, -1.0) for a, b in LOC], axis=1)
    # local matrices
    Ilam = (np.ones((4, 4)) + np.eye(4))/20.0                                          # int lambda_a lambda_b / V
    GG = np.einsum('mai,mbi->mab', g, g)                                                # grad.grad
    Ml = np.zeros((len(T), 6, 6)); Kl = np.zeros((len(T), 6, 6))
    curl = np.stack([2*np.cross(g[:, i], g[:, j]) for i, j in LOC], axis=1)              # (m,6,3)
    for e, (i, j) in enumerate(LOC):
        for f, (k, l) in enumerate(LOC):
            Ml[:, e, f] = (Ilam[i, k]*GG[:, j, l] - Ilam[i, l]*GG[:, j, k] - Ilam[j, k]*GG[:, i, l] + Ilam[j, l]*GG[:, i, k])*vol
    Kl = np.einsum('mei,mfi->mef', curl, curl)*vol[:, None, None]
    S = sgn[:, :, None]*sgn[:, None, :]
    rows = np.repeat(eidx, 6, axis=1).ravel(); cols = np.tile(eidx, (1, 6)).ravel()
    ne = len(edges)
    M = sp.coo_matrix(((Ml*S).ravel(), (rows, cols)), shape=(ne, ne)).tocsr()
    K = sp.coo_matrix(((Kl*S).ravel(), (rows, cols)), shape=(ne, ne)).tocsr()
    return dict(X=X, Xt=Xt, T=T, edges=edges, eidx=eidx, sgn=sgn, M=M, K=K, free=np.ones(ne, bool),
                bverts=np.array([], int), npts=n_int, minvol=float(vol.min()))

def gradient_op(edges, nv):
    ne = len(edges); r = np.repeat(np.arange(ne), 2); c = edges.ravel()
    d = np.tile([-1.0, 1.0], ne)
    return sp.csr_matrix((d, (r, c)), shape=(ne, nv))

def spectrum(m):
    f = m["free"]; K = m["K"][f][:, f]; M = m["M"][f][:, f]
    vals = []
    u = (2*np.pi)**2
    for s_, k_ in ((1.2, 40), (2.6, 46)):
        w = sla.eigsh(K, k=k_, M=M, sigma=s_*u, which='LM', return_eigenvectors=False)
        vals.extend(w)
    v = np.sort(np.array([x for x in vals if x > 0.3*u]))
    uniq = [v[0]]
    for x in v[1:]:
        if abs(x - uniq[-1]) > 1e-7*x: uniq.append(x)
    return np.array(uniq)/(2*np.pi)**2

def run(n_int, seed):
    t0 = time.time(); m = build(n_int, seed)
    # G1 gauge modes
    rng = np.random.default_rng(seed+1); G = gradient_op(m["edges"], m["npts"])
    phi = rng.normal(size=m["npts"])
    a = G @ phi; f = m["free"]
    Kf = m["K"][f][:, f]; r = Kf @ a[f]
    g1 = float(np.linalg.norm(r)/(sp.linalg.norm(Kf)*np.linalg.norm(a[f])))
    lam = spectrum(m)
    exact = np.array([1]*12 + [2]*24, float)
    low = lam[:36]
    errw = np.abs(np.sqrt(low) - np.sqrt(exact))/np.sqrt(exact)
    clusters = {}
    for lo, hi, name in ((0.5, 1.5, "1"), (1.5, 2.5, "2"), (2.5, 3.5, "3")):
        sel = lam[(lam > lo) & (lam < hi)]
        clusters[name] = dict(n=int(len(sel)), mean_omega_over_2pi=float(np.sqrt(sel).mean()) if len(sel) else None)
    # G4 monopoles: random compact angles on edges, zero on boundary edges (perfect conductor)
    A = rng.uniform(-np.pi, np.pi, size=len(m["edges"])); A[~f] = 0.0
    T = m["T"]; eidx, sgn = m["eidx"], m["sgn"]
    eloc = {e: n for n, e in enumerate(LOC)}
    def edge_val(tt, i, j):   # oriented i->j within tet (local indices), A along that direction
        n = eloc[(min(i, j), max(i, j))]; v = A[eidx[:, n]]*sgn[:, n]
        return v if i < j else -v
    def wrap(x): return (x + np.pi) % (2*np.pi) - np.pi
    Xt = m["Xt"]; tot = np.zeros(len(T))
    for opp, (i, j, k) in ((0, (1, 2, 3)), (1, (0, 2, 3)), (2, (0, 1, 3)), (3, (0, 1, 2))):
        flux = edge_val(T, i, j) + edge_val(T, j, k) + edge_val(T, k, i)
        # orient outward: normal of (i,j,k) must point away from the opposite vertex
        pi_, pj, pk, po = Xt[:, i], Xt[:, j], Xt[:, k], Xt[:, opp]
        nrm = np.cross(pj - pi_, pk - pi_); out = np.einsum('mi,mi->m', nrm, pi_ - po) > 0
        tot += wrap(np.where(out, flux, -flux))
    mono = tot/(2*np.pi)
    g4_frac = float(np.abs(mono - np.round(mono)).max()); g4_sum = int(np.round(mono).sum())
    return dict(n_int=n_int, points=m["npts"], tets=len(T), min_tet_vol=m["minvol"], edges=len(m["edges"]), G1_rel=g1,
                lowest_omega2_over_2pi_sq=[float(x) for x in low], max_rel_omega_err=float(errw.max()),
                clusters=clusters, G4_max_frac=g4_frac, G4_sum=g4_sum, monopole_count=int(np.abs(np.round(mono)).sum()),
                seconds=time.time()-t0)

if __name__ == "__main__":
    sizes = [int(x) for x in sys.argv[1:]] or [2000, 8000]
    out = {str(n): run(n, 235) for n in sizes}
    print(json.dumps(out, indent=1)); json.dump(out, open("randlight.json", "w"), indent=1)
