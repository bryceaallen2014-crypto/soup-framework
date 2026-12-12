"""v344 (see curvsel2_predeclared.md): exact-solver fit of interior curvature to the sponge data."""
import json, math, numpy as np
from msurf import cap_area, tube_area, tg_cap_area
from flat_twocap import flatI
chk = []
for f in (0.2, 0.4): chk.append(abs(cap_area(f, 0) / (math.pi * math.sin(math.acos(1 - 2 * f))**2) - 1))
for f in (0.35, 0.45): chk.append(abs(((2 * cap_area(f, 0) - tube_area(f, 0)) / (4 * math.pi)) / flatI(f) - 1))
for k in (-0.5, 0.5):
    for f in (0.2, 0.4): chk.append(abs(cap_area(f, k) / tg_cap_area(f, k) - 1))
valid = max(chk) <= 1e-4; print('validation max rel dev', max(chk), valid, flush=True)
d = json.load(open('twocap.json')); b = d['by_N']['3200']; caps = np.array(b['caps']); Sh = caps[-1]; N = 3200
Ivals = [b['I_over_N'][d['f'].index(f)] * N / Sh for f in (0.35, 0.40, 0.45)]
data = np.array(list(caps[:4] / Sh) + Ivals); err = 0.05 * data
kaps = np.round(np.arange(-0.9, 0.9001, 0.05), 2); rows = []
for k in kaps:
    Sh_m = cap_area(0.5, k); m = [cap_area(f, k) / Sh_m for f in (0.1, 0.2, 0.3, 0.4)]
    for f in (0.35, 0.40, 0.45):
        t = tube_area(f, k); dd = cap_area(f, k); m.append(max(0.0, 2 * dd - t) / Sh_m if t is not None else 0.0)
    m = np.array(m); r = (m - data) / err
    rows.append(dict(kappa=float(k), model=m.tolist(), chi2=float(r @ r), chi2_single=float(r[:4] @ r[:4]), chi2_two=float(r[4:] @ r[4:])))
    print(k, round(rows[-1]['chi2'], 2), m.round(3).tolist(), flush=True)
chi = np.array([r['chi2'] for r in rows]); i0 = int(chi.argmin()); kb = float(kaps[i0]); cmin = float(chi[i0]); c0 = float(chi[list(kaps).index(0.0)])
inside = kaps[chi - cmin <= 1]
if not valid: cls = 'INVALID'
elif abs(kb) <= 0.15 and c0 - cmin <= 1: cls = 'FLAT SELECTED'
elif c0 - cmin > 4: cls = 'CURVED SELECTED (' + ('open' if kb < 0 else 'closed') + ')'
else: cls = 'INCONCLUSIVE'
def best(key):
    c = np.array([r[key] for r in rows]); return float(kaps[int(c.argmin())])
res = dict(validation=dict(max_dev=max(chk), pass_=bool(valid)), data=data.tolist(), rows=rows, best_kappa=kb, chi2_min=cmin, chi2_flat=c0,
           interval=[float(inside.min()), float(inside.max())], chi2_per_point=cmin / 7, best_single_only=best('chi2_single'), best_two_only=best('chi2_two'), verdict=cls)
json.dump(res, open('curvsel2.json', 'w'), indent=1)
print('data', data.round(3).tolist()); print({k: res[k] for k in ('best_kappa', 'chi2_min', 'chi2_flat', 'interval', 'chi2_per_point', 'best_single_only', 'best_two_only', 'verdict')})
