"""v333 (see fingerprint_predeclared.md): non-S8 fingerprints of the three dark-energy-only mechanisms."""
import json, numpy as np, itertools
src = open('growthtb.py').read().split("g0 = out")[0]
src = src.replace("def gchi2(M, Ocl, Om0):\n", "REC = []\ndef gchi2(M, Ocl, Om0):\n    REC.append((M, Ocl, Om0))\n")
ns = {'__name__': 'fp'}; exec(src, ns)
names = ['LCDM', 'QCD', 'particle_rate', 'dec4_drain', 'overshoot']
c_cm = 2.998e10; yr20 = 20 * 3.156e7; Mpc_km = 3.0857e19
tab = {}
for nm, (M, Ocl, Om0) in zip(names, ns['REC']):
    if nm == 'dec4_drain': continue
    z = M.zg; E = np.array([float(M.Ei(x)) for x in z]) if nm != 'LCDM' else np.asarray(M.E)
    X = M.Om * (1 + z)**3 + M.Or * (1 + z)**4; de = E**2 - X
    H = {str(zz): float(M.Ei(zz)) * 100 * M.h for zz in (3.0, 4.0, 5.0)}
    zs = 0.02; w0 = -1 + (np.log(np.interp(zs, z, de)) - np.log(np.interp(0, z, de))) / (3 * np.log(1 + zs))
    H0s = 100 * M.h / Mpc_km
    dv = {str(zz): float(c_cm * H0s * yr20 * (1 - float(M.Ei(zz)) / (1 + zz))) for zz in (0.5, 3.0, 4.0)}
    zg, D, f = ns['stats'](M, Ocl); o = np.argsort(zg); zg, D = zg[o], D[o]
    g = (1 + zg) * D; g = g / np.interp(30, zg, g); m = zg <= 3
    A = float(np.trapezoid(np.abs(np.gradient(g[m], zg[m])), zg[m]))
    tab[nm] = dict(H=H, w0=float(w0), dv_cm_s=dv, ISW=A); print(nm, tab[nm], flush=True)
for k in tab: tab[k]['ISW_ratio'] = tab[k]['ISW'] / tab['LCDM']['ISW']
def sep(a, b):
    A, B = tab[a], tab[b]; s = {}
    for zz in A['H']: s['H@' + zz] = abs(A['H'][zz] / B['H'][zz] - 1) / 0.01
    s['w0'] = abs(A['w0'] - B['w0']) / 0.02
    for zz in A['dv_cm_s']: s['dv@' + zz] = abs(A['dv_cm_s'][zz] - B['dv_cm_s'][zz]) / 1.0
    s['ISW'] = abs(A['ISW_ratio'] - B['ISW_ratio']) / 0.10
    return s
de3 = ['QCD', 'particle_rate', 'overshoot']; pairs = {}
for a, b in itertools.combinations(de3, 2):
    s = sep(a, b); best = max(s, key=s.get); pairs[a + '|' + b] = dict(sigmas=s, best=best, best_sigma=s[best], separated=s[best] >= 3)
nsep = sum(p['separated'] for p in pairs.values())
N1 = 'PASS' if nsep == 3 else ('PARTIAL' if nsep else 'FAIL')
vsL = {m: max(sep(m, 'LCDM').items(), key=lambda kv: kv[1]) for m in de3}
res = dict(table=tab, pairs=pairs, N1=N1, n_separated=nsep, best_vs_LCDM=vsL)
json.dump(res, open('fingerprint.json', 'w'), indent=1)
for p, v in pairs.items(): print(p, v['best'], round(v['best_sigma'], 2), {k: round(x, 2) for k, x in v['sigmas'].items()})
print('N1', N1, 'vs LCDM', vsL)
