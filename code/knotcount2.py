"""v187: bigger box; knots in both field components; signed linking (Hopf-type hand). See knotcount2_predeclared.md"""
import numpy as np, sys, json
sys.path.insert(0, "code")
import knotcount as K

K.N, K.NL = 256, 16
K.LAM = K.N / K.NL

def build_two(eps, seed):
    N, NL = K.N, K.NL
    rng = np.random.default_rng(seed)
    r = np.arange(-NL - 1, NL + 2)
    nx, ny, nz = np.meshgrid(r, r, r, indexing="ij")
    mag = np.sqrt(nx**2 + ny**2 + nz**2)
    sel = (mag > NL - 0.5) & (mag < NL + 0.5)
    ks = np.stack([nx[sel], ny[sel], nz[sel]], 1).astype(float)
    Fa = np.zeros((N, N, N), complex); Fb = np.zeros((N, N, N), complex)
    for n in ks:
        kh = n / np.linalg.norm(n)
        ref = np.array([0, 0, 1.0]) if abs(kh[2]) < 0.9 else np.array([1.0, 0, 0])
        e1 = np.cross(ref, kh); e1 /= np.linalg.norm(e1); e2 = np.cross(kh, e1)
        sig = 1 if rng.random() < (1 + eps) / 2 else -1
        pol = (e1 + 1j * sig * e2) / np.sqrt(2)
        ph = np.exp(2j * np.pi * rng.random())
        i, j, k = (int(v) % N for v in n)
        Fa[i, j, k] += ph * pol[2]; Fb[i, j, k] += ph * pol[0]
    return np.fft.ifftn(Fa), np.fft.ifftn(Fb), len(ks)

def safe_det(P):
    # pyknotid's Gauss-code simplifier sometimes crashes; retry from a rotated viewpoint (disclosed)
    rng = np.random.default_rng(0)
    for _ in range(4):
        try:
            return K.knot_det(P)
        except Exception:
            q, _r = np.linalg.qr(rng.normal(size=(3, 3))); P = P @ q
    return -1

def linking(P, Q):
    P = P[:: max(1, len(P) // 600)]; Q = Q[:: max(1, len(Q) // 600)]
    TP = np.roll(P, -1, 0) - P; MP = P + TP / 2
    TQ = np.roll(Q, -1, 0) - Q; MQ = Q + TQ / 2
    R = MP[:, None, :] - MQ[None, :, :]
    d = np.linalg.norm(R, axis=2)
    cr = np.cross(TP[:, None, :], TQ[None, :, :])
    return np.sum(np.einsum("ijk,ijk->ij", cr, R) / d**3) / (4 * np.pi)

def closed_loops(psi):
    return [K.smooth(P) for P, c in K.trace(psi) if c and len(P) >= 8]

def run(eps, seed):
    pa, pb, nk = build_two(eps, seed)
    A = closed_loops(pa); del pa
    B = closed_loops(pb); del pb
    knots = []; skipped = 0
    for comp, Ls in (("a", A), ("b", B)):
        for P in Ls:
            if len(P) > 8000: skipped += 1; continue
            if len(P) < 24: continue  # shortest cubic-lattice knot has 24 steps (disclosed, not in pre-registration)
            d = safe_det(P)
            if d < 0: skipped += 1; continue
            if d > 1: knots.append(dict(comp=comp, n=len(P), det=d,
                                        rg=float(np.sqrt(((P - P.mean(0))**2).sum(1).mean()) / K.LAM)))
    box = lambda P: (P.min(0), P.max(0))
    bA = [box(P) for P in A]; bB = [box(P) for P in B]
    links = []
    for i, P in enumerate(A):
        for j, Q in enumerate(B):
            if np.all(bA[i][0] <= bB[j][1]) and np.all(bB[j][0] <= bA[i][1]):
                lk = linking(P, Q)
                if abs(lk) > 0.5: links.append(lk)
    return dict(eps=eps, seed=seed, nwaves=nk, nA=len(A), nB=len(B), skipped=skipped,
                knots=knots, links=links,
                maxrg=float(max(np.sqrt(((P - P.mean(0))**2).sum(1).mean()) for P in A + B) / K.LAM))

if __name__ == "__main__":
    eps, seed = float(sys.argv[1]), int(sys.argv[2])
    out = run(eps, seed)
    json.dump(out, open(f"code/knotcount_out/v187_e{eps:+.0f}_s{seed}.json", "w"))
    print(eps, seed, "closed", out["nA"], out["nB"], "knots", len(out["knots"]), "skipped", out["skipped"],
          "linked pairs", len(out["links"]), "sum Lk %.2f" % sum(out["links"]), "max rg %.1f" % out["maxrg"], flush=True)
