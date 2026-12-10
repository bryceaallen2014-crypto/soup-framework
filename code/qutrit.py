"""v229: qutrit rerun of the entanglement-storage bridge (v127-v130). See qutrit_predeclared.md"""
import numpy as np, itertools, json
d = 3; w = np.exp(2j*np.pi/3); ln3 = np.log(3)

def ket(*idx):
    v = np.zeros(d**len(idx), complex); v[np.ravel_multi_index(idx, (d,)*len(idx))] = 1; return v

def entropy(psi, keep, n):
    """von Neumann entropy (nats) of qutrits `keep` in pure state psi on n qutrits."""
    t = psi.reshape((d,)*n); rest = [i for i in range(n) if i not in keep]
    m = np.transpose(t, list(keep)+rest).reshape(d**len(keep), -1)
    s = np.linalg.svd(m, compute_uv=False)**2; s = s[s > 1e-15]
    return float(-(s*np.log(s)).sum())

# [[3,1,2]]_3 encoding isometry V: C^3 -> C^27
code = [(ket(0,0,0)+ket(1,1,1)+ket(2,2,2))/np.sqrt(3),
        (ket(0,1,2)+ket(1,2,0)+ket(2,0,1))/np.sqrt(3),
        (ket(0,2,1)+ket(1,0,2)+ket(2,1,0))/np.sqrt(3)]
V = np.stack(code, axis=1)   # 27 x 3
out = {}

# U1a erasure: reference R maximally entangled with one logical qutrit -> 4 qutrits (R + 3 physical)
psi = sum(np.kron(ket(k), code[k]) for k in range(3))/np.sqrt(3)
I_single = [entropy(psi, [0], 4) + entropy(psi, [q], 4) - entropy(psi, [0, q], 4) for q in (1, 2, 3)]
I_pair = [entropy(psi, [0], 4) + entropy(psi, list(p), 4) - entropy(psi, [0]+list(p), 4) for p in ((1, 2), (1, 3), (2, 3))]
out["U1_I_R_single"] = I_single; out["U1_I_R_pair"] = I_pair; out["2ln3"] = 2*ln3
U1_erasure = max(abs(x) for x in I_single) < 1e-9 and max(abs(x-2*ln3) for x in I_pair) < 1e-9

# CGLMP for d=3 (standard settings), unencoded and encoded
def basis(phase, sign):
    return [np.array([w**(sign*j*(k+phase)) for j in range(3)])/np.sqrt(3) for k in range(3)]
A = [basis(0.0, +1), basis(0.5, +1)]; B = [basis(-0.25, -1), basis(0.25, -1)]   # beta order calibrated to the known unencoded value 2.8729 (disclosed)
def probs(state, Pa, Pb):
    P = np.zeros((3, 3))
    for k in range(3):
        for l in range(3):
            P[k, l] = np.linalg.norm(np.kron(Pa[k].conj(), Pb[l].conj()) @ state)**2 if Pa[k].size*Pb[l].size == state.size else 0
    return P
def cglmp(Pfun):
    """Standard CGLMP (Collins et al. 2002), d = 3:
    [P(A1=B1)+P(B1=A2+1)+P(A2=B2)+P(B2=A1)] - [P(A1=B1-1)+P(B1=A2)+P(A2=B2-1)+P(B2=A1-1)]; M[k,l] = P(A_a=k, B_b=l)."""
    def p(a, b, rel):  # rel(k, l) -> bool
        M = Pfun(a, b); return sum(M[k, l] for k in range(3) for l in range(3) if rel(k, l))
    plus = p(0, 0, lambda k, l: k == l) + p(1, 0, lambda k, l: l == (k+1) % 3) + p(1, 1, lambda k, l: k == l) + p(0, 1, lambda k, l: l == k)
    minus = p(0, 0, lambda k, l: k == (l-1) % 3) + p(1, 0, lambda k, l: l == k) + p(1, 1, lambda k, l: k == (l-1) % 3) + p(0, 1, lambda k, l: l == (k-1) % 3)
    return plus - minus
# (v229 disclosure: the first run used a mis-assembled term list and gave 0.103 for the unencoded state; replaced by the standard form
#  above, and Bob's two phases were swapped to reproduce the known plain value 2.8729; both before any criterion was judged.)
phi = sum(np.kron(ket(j), ket(j)) for j in range(3))/np.sqrt(3)
def P_plain(a, b): return np.array([[abs(np.kron(A[a][k].conj(), B[b][l].conj()) @ phi)**2 for l in range(3)] for k in range(3)])
enc = np.kron(V, V) @ phi                 # 729-dim: patch A (qutrits 0-2), patch B (3-5)
def P_enc(a, b):
    M = np.zeros((3, 3))
    for k in range(3):
        for l in range(3):
            pa = V @ A[a][k]; pb = V @ B[b][l]      # patch-local logical projector |pa><pa| on 3 qutrits each
            M[k, l] = abs(np.kron(pa.conj(), pb.conj()) @ enc)**2
    return M
I_plain = float(cglmp(P_plain)); I_enc = float(cglmp(P_enc))
out["U1_CGLMP_plain"] = I_plain; out["U1_CGLMP_encoded"] = I_enc
U1 = U1_erasure and abs(I_enc - I_plain) < 1e-6 and I_enc > 2.8

# U2 link cost
S_patch = entropy(enc, [0, 1, 2], 6); out["U2_S_patch"] = S_patch; U2 = abs(S_patch - ln3) < 1e-9

# U3 AME(4,3) perfect tensor and a chain of three
T = np.zeros((3,)*4, complex)
for i in range(3):
    for j in range(3): T[i, j, (i+j) % 3, (i+2*j) % 3] = 1/3
ame = all(abs(entropy(T.reshape(-1), list(p), 4) - 2*ln3) < 1e-9 for p in itertools.combinations(range(4), 2))
out["U3_AME_ok"] = ame
# chain: T1(a1,a2,a3,x) T2(x,b1,y,b2) T3(y,c1,c2,c3); boundary circle order: a1 a2 a3 b1 c1 c2 c3 b2
S8 = np.einsum('abcx,xdye,yfgh->abcdfghe', T, T, T).reshape(-1)
S8 = S8/np.linalg.norm(S8)
owner = {0: 'T1', 1: 'T1', 2: 'T1', 3: 'T2', 4: 'T3', 5: 'T3', 6: 'T3', 7: 'T2'}
edges = [('T1', 'T2'), ('T2', 'T3')]
def mincut(region):
    best = 99
    for side in itertools.product([0, 1], repeat=3):
        inside = dict(zip(['T1', 'T2', 'T3'], side))
        cut = sum(1 for q in range(8) if (q in region) != bool(inside[owner[q]]))
        cut += sum(1 for u, v in edges if inside[u] != inside[v])
        best = min(best, cut)
    return best
viol = 0; arcs = 0
for start in range(8):
    for L in range(1, 8):
        reg = [(start+i) % 8 for i in range(L)]; arcs += 1
        if abs(entropy(S8, sorted(reg), 8) - mincut(set(reg))*ln3) > 1e-9: viol += 1
out["U3_arcs"] = arcs; out["U3_violations"] = viol; U3 = ame and viol == 0

# U4 no-signalling
rng = np.random.default_rng(229)
def rho_B(state):
    m = state.reshape(27, 27); return m.T @ m.conj()
rB0 = rho_B(enc); dev = 0
for _ in range(20):
    X = rng.normal(size=(27, 27)) + 1j*rng.normal(size=(27, 27)); U, _ = np.linalg.qr(X)
    dev = max(dev, np.abs(rho_B(np.kron(U, np.eye(27)) @ enc) - rB0).max())
out["U4_max_dev"] = float(dev); U4 = dev < 1e-12
out.update(U1=U1, U2=U2, U3=U3, U4=U4)
out = {k: (bool(v) if isinstance(v, np.bool_) else v) for k, v in out.items()}
print(json.dumps(out, indent=1)); json.dump(out, open("qutrit.json", "w"), indent=1)
