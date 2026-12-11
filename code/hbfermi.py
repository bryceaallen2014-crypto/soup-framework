"""v320 (see hbfermi_predeclared.md): native statistics of 3-state cells (Fradkin-Kadanoff) and BKSF fermions on a honeycomb, qubit vs qutrit cells."""
import numpy as np, json, itertools
from functools import reduce
import scipy.sparse as sp
def kron(*ops): return reduce(lambda a, b: sp.kron(a, b, format='csr'), ops)
# C1: Z3 clock and shift on a 3-cell chain
w = np.exp(2j * np.pi / 3); Zc = sp.diags([1, w, w**2]).tocsr(); Xc = sp.csr_matrix(np.roll(np.eye(3), 1, axis=0)); I3 = sp.identity(3, format='csr')
L = 3
def site(op, j): return kron(*[op if k == j else I3 for k in range(L)])
def string(j): return reduce(lambda a, b: a @ b, [site(Zc, k) for k in range(j)], sp.identity(3**L, format='csr'))
chi = [string(j) @ site(Xc, j) for j in range(L)]
A = (chi[0] @ chi[1]).toarray(); B = (chi[1] @ chi[0]).toarray()
idx = np.unravel_index(np.argmax(np.abs(B)), B.shape); phase = A[idx] / B[idx]
out = dict(C1_phase=[float(phase.real), float(phase.imag)], C1_is_Z3=bool(abs(phase - w) < 1e-12 or abs(phase - w.conjugate()) < 1e-12),
           C1_is_fermion=bool(abs(phase + 1) < 1e-12))
# honeycomb patches: list of edges
hex1 = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]
hex2 = hex1 + [(1, 6), (6, 7), (7, 8), (8, 9), (9, 2)]          # second hexagon sharing edge (1,2)
def bksf(edges, d, X, Z):
    I = sp.identity(d, format='csr'); E = len(edges)
    def onE(op, e): return kron(*[op if k == e else I for k in range(E)])
    verts = sorted({v for e in edges for v in e})
    inc = {v: [i for i, e in enumerate(edges) if v in e] for v in verts}
    Bv = {v: reduce(lambda a, b: a @ b, [onE(Z, e) for e in inc[v]]) for v in verts}
    Ae = {}
    for i, (j, k) in enumerate(edges):
        op = onE(X, i)
        for e in inc[j]:
            if e < i: op = onE(Z, e) @ op
        for e in inc[k]:
            if e < i: op = onE(Z, e) @ op
        Ae[i] = op
    return verts, inc, Bv, Ae
def check(edges, d, X, Z, proj=None):
    verts, inc, Bv, Ae = bksf(edges, d, X, Z)
    P = proj
    def nrm(M):
        if P is not None: M = P @ M @ P
        return abs(M).max() if M.nnz else 0.0
    worst = 0.0
    for i, j in itertools.combinations(range(len(edges)), 2):
        share = len(set(edges[i]) & set(edges[j])) == 1
        M = Ae[i] @ Ae[j] + Ae[j] @ Ae[i] if share else Ae[i] @ Ae[j] - Ae[j] @ Ae[i]
        worst = max(worst, nrm(M))
    for v in verts:
        for i, e in enumerate(edges):
            M = Bv[v] @ Ae[i] + Ae[i] @ Bv[v] if v in e else Bv[v] @ Ae[i] - Ae[i] @ Bv[v]
            worst = max(worst, nrm(M))
    return float(worst)
Xq = sp.csr_matrix([[0, 1], [1, 0]]); Zq = sp.diags([1, -1]).tocsr()
out['C2_hex1'] = check(hex1, 2, Xq, Zq); out['C2_hex2'] = check(hex2, 2, Xq, Zq)
X3 = sp.csr_matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]]); Z3 = sp.diags([1, -1, 1]).tocsr()
out['C3_full_qutrit'] = check(hex1, 3, X3, Z3)
p1 = sp.diags([1, 1, 0]).tocsr(); Pfrozen = kron(*[p1] * len(hex1))
out['C3_state2_frozen'] = check(hex1, 3, X3, Z3, proj=Pfrozen)
out['C2'] = bool(out['C2_hex1'] < 1e-12 and out['C2_hex2'] < 1e-12)
out['C3_full_fails'] = bool(out['C3_full_qutrit'] > 1e-6); out['C3_frozen_ok'] = bool(out['C3_state2_frozen'] < 1e-12)
out['cells_per_fermion_mode'] = 1.5; out['capacity_used'] = float(np.log(2) / np.log(3))
out['verdict'] = 'PASS (possible, not native)' if (out['C2'] and out['C3_frozen_ok']) else 'FAIL'
json.dump(out, open('hbfermi.json', 'w'), indent=1); print(json.dumps(out, indent=1))
