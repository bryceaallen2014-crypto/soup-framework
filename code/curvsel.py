"""v343 (see curvsel_predeclared.md): fit the interior curvature kappa to the sponge's cap and two-cap data via RT minimal surfaces."""
import json, math, numpy as np
from scipy.optimize import minimize
from flat_twocap import flatI
M = 80
def area(P, kap):
    rho, z = P[:, 0], P[:, 1]; rm = 0.5 * (rho[1:] + rho[:-1]); zm = 0.5 * (z[1:] + z[:-1]); r2 = rm**2 + zm**2
    Om = 1 / (1 + kap * r2); ds = np.hypot(np.diff(rho), np.diff(z))
    pen = 1e3 * np.sum(np.clip(rho**2 + z**2 - 1, 0, None))
    return float(np.sum(2 * math.pi * rm * Om**2 * ds)) + pen
def cap_area(f, kap):
    th = math.acos(1 - 2 * f); a, h = math.sin(th), math.cos(th)
    t = np.linspace(0, 1, M); r0 = a * (1 - t); z0 = np.full(M, h)
    def F(x):
        rho = np.concatenate([[a], x[:M - 2], [0.0]]); z = np.concatenate([[h], x[M - 2:]]); return area(np.stack([rho, z], 1), kap)
    x0 = np.concatenate([r0[1:-1], z0[1:]]); b = [(0, 1)] * (M - 2) + [(-1, 1)] * (M - 1)
    r = minimize(F, x0, method='L-BFGS-B', bounds=b, options=dict(maxiter=5000)); return r.fun
def tube_area(f, kap):
    th = math.acos(1 - 2 * f); a, h = math.sin(th), math.cos(th)
    best = np.inf
    for neck in (0.9, 0.7, 0.5):
        zz = np.linspace(h, -h, M); rr = a - (a - neck * a) * (1 - (zz / h)**2)
        def F(x):
            rho = np.concatenate([[a], x[:M - 2], [a]]); z = np.concatenate([[h], x[M - 2:], [-h]]); return area(np.stack([rho, z], 1), kap)
        x0 = np.concatenate([rr[1:-1], zz[1:-1]]); b = [(0, 1)] * (M - 2) + [(-1, 1)] * (M - 2)
        r = minimize(F, x0, method='L-BFGS-B', bounds=b, options=dict(maxiter=5000)); best = min(best, r.fun)
    return best
def model(kap):
    Sh = cap_area(0.5, kap)
    caps = [cap_area(f, kap) / Sh for f in (0.1, 0.2, 0.3, 0.4)]
    I = []
    for f in (0.30, 0.35, 0.40, 0.45):
        d = cap_area(f, kap); t = tube_area(f, kap); I.append(max(0.0, 2 * d - t) / Sh)
    return np.array(caps + I), Sh
# validity at kappa = 0
v, Sh0 = model(0.0)
flat_caps = [4 * f * (1 - f) for f in (0.1, 0.2, 0.3, 0.4)]; flat_I = [flatI(f) / 0.25 for f in (0.30, 0.35, 0.40, 0.45)]
ref = np.array(flat_caps + flat_I); valid_dev = (np.abs(v - ref) / ref).tolist(); valid = bool(max(valid_dev) <= 0.02 and abs(Sh0 / math.pi - 1) <= 0.02)
print('validity', valid, [round(x, 4) for x in valid_dev], Sh0 / math.pi, flush=True)
# data
d = json.load(open('twocap.json'))['by_N']['3200']; caps = np.array(d['caps']); Sh = caps[-1]; N = 3200
fsI = json.load(open('twocap.json'))['f']; Iv = {f: d['I_over_N'][fsI.index(f)] * N / Sh for f in (0.30, 0.35, 0.40, 0.45)}
data = np.array([caps[0] / Sh, caps[1] / Sh, caps[2] / Sh, caps[3] / Sh] + [Iv[f] for f in (0.30, 0.35, 0.40, 0.45)])
err = 0.05 * data
kaps = np.concatenate([np.linspace(-0.9, -0.1, 9), np.linspace(-0.05, 0.05, 3), np.linspace(0.1, 1.0, 10), [1.5, 2.0, 3.0]])
chi = []; preds = {}
for k in kaps:
    m, _ = model(float(k)); c = float(np.sum(((m - data) / err)**2)); chi.append(c); preds[f'{k:.3f}'] = m.tolist(); print(round(k, 3), round(c, 2), m.round(3).tolist(), flush=True)
chi = np.array(chi); i0 = int(chi.argmin()); kb = float(kaps[i0]); cmin = float(chi[i0])
inside1 = kaps[chi - cmin <= 1]; chi0 = float(chi[np.argmin(np.abs(kaps))])
if abs(kb) <= 0.15 and chi0 - cmin <= 1: cls = 'FLAT SELECTED'
elif chi0 - cmin > 4: cls = 'CURVED SELECTED (' + ('open' if kb < 0 else 'closed') + ')'
else: cls = 'INCONCLUSIVE'
res = dict(validity=dict(pass_=valid, dev=valid_dev), data=data.tolist(), kappas=kaps.tolist(), chi2=chi.tolist(), best_kappa=kb, chi2_min=cmin,
           chi2_flat=chi0, interval_dchi2_1=[float(inside1.min()), float(inside1.max())], chi2_per_point=cmin / 8, verdict=cls, preds=preds)
json.dump(res, open('curvsel.json', 'w'), indent=1)
print({k: res[k] for k in ('best_kappa', 'chi2_min', 'chi2_flat', 'interval_dchi2_1', 'verdict')}); print('data', data.round(3).tolist())
