"""v294 (see sixring_predeclared.md): six grazing collisions in one plane - sky pattern for central and typical observers."""
import numpy as np, json, scipy.special as sps
rng = np.random.default_rng(294)
chis = {'0.0018': np.sqrt(0.0018) * 3.15, '0.0005': np.sqrt(0.0005) * 3.15}
U = np.array([[np.cos(k * np.pi / 3), np.sin(k * np.pi / 3), 0.0] for k in range(6)])
def normals(delta): return np.hstack([np.full((6, 1), np.sinh(delta)), np.cosh(delta) * U])
def mink(x, n): return -x[..., :1] * n[:, 0] + x[..., 1:] @ n[:, 1:].T
out = {'chi_ls': {k: float(v) for k, v in chis.items()}, 'S1': {}, 'S2': {}}
deltas = [0.02, 0.05, 0.1, 0.13, 0.2, 0.5, 1.0]
for ok, chi in chis.items():
    for d in deltas:
        vis = d < chi
        out['S1'][f'Ok{ok}_delta{d}'] = dict(discs=6 if vis else 0,
              disc_radius_deg=float(np.degrees(np.arccos(np.tanh(d) / np.tanh(chi)))) if vis else None)
# S2: observers uniform in hyperbolic volume within R
def sample(R, n):
    r = np.linspace(0, R, 20001); c = np.cumsum(np.sinh(r)**2); c /= c[-1]
    rr = np.interp(rng.random(n), c, r); v = rng.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    return np.hstack([np.cosh(rr)[:, None], np.sinh(rr)[:, None] * v])
NS = 400000
for R in (1, 2, 3):
    X = sample(R, NS)
    for ok, chi in chis.items():
        for d in deltas:
            k = (np.abs(mink(X, normals(d))) < np.sinh(chi)).sum(1)
            P = np.bincount(k, minlength=7) / NS
            p1 = 1 - P[0]; p3 = P[3:].sum()
            out['S2'][f'R{R}_Ok{ok}_delta{d}'] = dict(P=[float(x) for x in P], P_ge1=float(p1), P_ge3=float(p3),
                                                    P_ge3_given_ge1=float(p3 / p1) if p1 > 0 else None)
best = max((v['P_ge3_given_ge1'] or 0, k) for k, v in out['S2'].items() if v['P_ge1'] > 1e-3)
out['S2_best'] = dict(key=best[1], P_ge3_given_ge1=best[0])
out['S2_distinctive'] = bool(best[0] > 0.1)
# S3: multipoles of six equal caps (radius 10 deg) on the equator
th = np.linspace(0, np.pi, 721); ph = np.linspace(0, 2 * np.pi, 1441, endpoint=False)
T, P_ = np.meshgrid(th, ph, indexing='ij'); xyz = np.stack([np.sin(T) * np.cos(P_), np.sin(T) * np.sin(P_), np.cos(T)], -1)
f = (np.max(xyz @ U.T, axis=-1) > np.cos(np.radians(10))).astype(float)
dA = np.sin(T) * (th[1] - th[0]) * (ph[1] - ph[0])
Y = getattr(sps, 'sph_harm_y', None)
def alm(l, m):
    y = Y(l, m, T, P_) if Y else sps.sph_harm(m, l, P_, T)
    return np.sum(f * np.conj(y) * dA)
s3 = {}
for l in (2, 3, 6):
    a = {m: abs(alm(l, m))**2 for m in range(-l, l + 1)}; tot = sum(a.values())
    s3[l] = dict(frac_m0=float(a[0] / tot), frac_m_pm_l=float((a[l] + a[-l]) / tot), frac_m_pm6=float((a.get(6, 0) + a.get(-6, 0)) / tot))
out['S3'] = s3
out['S3_confirmed'] = bool(s3[2]['frac_m0'] > 0.99 and s3[3]['frac_m0'] > 0.99 and s3[6]['frac_m_pm6'] > 0.01)
print(json.dumps({k: out[k] for k in ('chi_ls', 'S1', 'S2_best', 'S2_distinctive', 'S3', 'S3_confirmed')}, indent=1))
for key in ('R1_Ok0.0018_delta0.1', 'R1_Ok0.0018_delta0.5', 'R3_Ok0.0018_delta0.1', 'R3_Ok0.0018_delta0.5', 'R3_Ok0.0018_delta1.0'):
    v = out['S2'][key]; print(key, 'P>=1 %.4f  P>=3 %.2e  P>=3|>=1 %.4f' % (v['P_ge1'], v['P_ge3'], v['P_ge3_given_ge1'] or 0))
json.dump(out, open('sixring.json', 'w'), indent=1)
