"""v305 (see ledgerz_predeclared.md): honeycomb ledger as a quantum conductor vs the horizon's membrane resistance Z0."""
import numpy as np, json, math
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
def honeycomb_sheet(nx, ny):
    # brick-wall honeycomb: sites (i,j); horizontal bonds (i,j)-(i+1,j); vertical bond (i,j)-(i,j+1) when (i+j) even.
    idx = lambda i, j: i * ny + j
    N = nx * ny; bonds = []
    for i in range(nx):
        for j in range(ny):
            if i + 1 < nx: bonds.append((idx(i, j), idx(i + 1, j)))
            if (i + j) % 2 == 0: bonds.append((idx(i, j), idx(i, (j + 1) % ny)))   # periodic in y
    # real-space geometry for bond length 1: horizontal bonds are zigzag (length 1, x-step sqrt3/2), vertical: armchair... use embedding
    # brick wall is topologically honeycomb: x-period per site sqrt3/2, y-period per two rows 3 -> per row 1.5
    L = (nx - 1) * math.sqrt(3) / 2; W = ny * 1.5
    G = lil_matrix((N, N))
    for a, b in bonds:
        G[a, a] += 1; G[b, b] += 1; G[a, b] -= 1; G[b, a] -= 1
    G = G.tocsr(); left = [idx(0, j) for j in range(ny)]; right = [idx(nx - 1, j) for j in range(ny)]
    fixed = np.zeros(N, bool); fixed[left] = fixed[right] = True; V = np.zeros(N); V[left] = 1.0
    free = ~fixed
    Vf = spsolve(G[free][:, free], -G[free][:, fixed] @ V[fixed]); V[free] = Vf
    I = sum(V[a] - V[b] for a, b in bonds if (a in left) != (b in left) and (a in left or b in left))
    I = (G @ V)[left].sum()
    R = 1.0 / I
    return R * W / L
rows = {f"{n}x{n//2*2}": float(honeycomb_sheet(n, n // 2 * 2) ) for n in (40, 80, 160)}
c_net = float(list(rows.values())[-1])
H0 = bool(abs(c_net / math.sqrt(3) - 1) < 0.02)
alpha = 1 / 137.035999
H1rows = {n: 2 * n / c_net for n in (1, 2, 3)}       # 1/alpha_pred
H1 = bool(any(105.9 / 2 <= v <= 137.04 * 2 for v in H1rows.values()))
n_needed = [c_net * 105.9 / 2, c_net * 137.04 / 2]
ledger_numbers = {'3': 3, '6': 6, 'ln3': math.log(3), '4ln3': 4 * math.log(3), '2pi': 2 * math.pi, '4pi': 4 * math.pi}
out = dict(R_sheet_over_R_link=rows, c_net=c_net, sqrt3=math.sqrt(3), H0=H0, inv_alpha_pred_by_n=H1rows, H1=H1,
           n_needed=n_needed, ledger_numbers=ledger_numbers, closest_ledger_number_to_n_needed=max(ledger_numbers.values()))
print(json.dumps(out, indent=1)); json.dump(out, open('ledgerz.json', 'w'), indent=1)
