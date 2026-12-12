"""v334 (see shed_predeclared.md + shed_amend_predeclared.md): analyse knotQ runs (T1) and the Q=1 bounds (T3)."""
import json, math, numpy as np
runs = {}
for a, b in [(1, 1), (2, 1), (1, 2), (3, 1), (1, 3)]:
    d = json.load(open(f'knot_shed_{a}_{b}.json')); f = d['log'][-1]
    valid = abs(abs(f['Q']) - a * b) <= 0.15 * a * b
    runs[f'{a},{b}'] = dict(Q_target=a * b, E=f['E'], E2=f['E2'], E4=f['E4'], Q=f['Q'], size=f['size'], steps=f['step'], valid=bool(valid))
best = {}
for Q in (1, 2, 3):
    c = [r for r in runs.values() if r['Q_target'] == Q and r['valid']]
    best[Q] = min(c, key=lambda r: r['E']) if c else None
E = {Q: (best[Q]['E'] if best[Q] else None) for Q in best}
res = dict(runs=runs, E=E)
if all(E.values()):
    C1 = E[2] < 2 * E[1] and E[3] < E[1] + E[2]
    p, lc = np.polyfit(np.log([1, 2, 3]), np.log([E[1], E[2], E[3]]), 1)
    res.update(C1='PASS' if C1 else 'FAIL', p=float(p), C2='PASS' if 0.65 <= p <= 0.85 else 'FAIL',
               work_per_split={'2->1+1': (2 * E[1] - E[2]) / E[1], '3->1+1+1': (3 * E[1] - E[3]) / E[1], '3->1+2': (E[1] + E[2] - E[3]) / E[1]},
               E_over_Q34={Q: E[Q] / Q**0.75 for Q in E})
else:
    res.update(C1='NOT COMPUTABLE', C2='NOT COMPUTABLE')
# T3
res['G1'] = dict(max_stable_ratio=3.0, needed=[206.8, 3477.0], verdict='FAIL (generation idea)', mu3e_limit=1e-12)
res['G2'] = dict(hbar_omega_over_E1_needed=[205.8, 3476.0], verdict='FAIL (knot no longer classical)')
try:
    import torch
    n = torch.tensor(np.load('knot_shed_1_1_field.npy').astype(np.float64)); N = n.shape[1]; L = 4.5; h = 2 * L / (N - 1)
    ax = torch.linspace(-L, L, N); X, Y, Z = torch.meshgrid(ax, ax, ax, indexing='ij')
    sl = (slice(None), slice(1, -1), slice(1, -1), slice(1, -1))
    dx = (n[:, 2:, 1:-1, 1:-1] - n[:, :-2, 1:-1, 1:-1]) / (2 * h); dy = (n[:, 1:-1, 2:, 1:-1] - n[:, 1:-1, :-2, 1:-1]) / (2 * h)
    dz = (n[:, 1:-1, 1:-1, 2:] - n[:, 1:-1, 1:-1, :-2]) / (2 * h)
    Xi, Yi, Zi = X[1:-1, 1:-1, 1:-1], Y[1:-1, 1:-1, 1:-1], Z[1:-1, 1:-1, 1:-1]
    dn = Xi * dx + Yi * dy + Zi * dz
    cr = lambda a, b: torch.cross(a, b, dim=0)
    NORM = 1 / (32 * math.pi**2 * math.sqrt(2))
    K = float(NORM * ((dn**2).sum(0) + (cr(dn, dx)**2).sum(0) + (cr(dn, dy)**2).sum(0) + (cr(dn, dz)**2).sum(0)).sum() * h**3)
    E4 = runs['1,1']['E4']; w = math.sqrt(E4 / K)
    res['breathing'] = dict(K=K, E4=E4, omega_soliton_units=w, note='omega in inverse soliton length units (c = 1); h-bar omega / E1 needs the unfixed coupling')
except Exception as e:
    res['breathing'] = dict(error=str(e))
json.dump(res, open('shed.json', 'w'), indent=1); print(json.dumps({k: v for k, v in res.items() if k != 'runs'}, indent=1))
for k, r in runs.items(): print(k, r)
