"""v284 (see qcdfade_predeclared.md): forecast and kill lines for adopted QCD dark energy (fork DE3-a)."""
import numpy as np, json
from scipy.optimize import minimize
from cosmo import Model, C
from qcdde2_lib import make, chi2   # same model as qcdde2.py

base = json.load(open('zas_baselines.json')); q = json.load(open('qcdde2.json'))
xb = q['QCD']['x']; c2b = q['QCD']['chi2']
opt = dict(xatol=1e-8, fatol=1e-6, maxiter=8000, maxfev=12000)
sets = [list(xb)]
prof = []
for zq in np.arange(0.30, 1.051, 0.05):
    f = lambda p: chi2([p[0], p[1], p[2], zq, p[3]], 'QCD')
    r = minimize(f, [xb[0], xb[1], xb[2], xb[4]], method='Nelder-Mead', options=opt)
    r = minimize(f, r.x, method='Nelder-Mead', options=opt)
    d = float(r.fun - c2b); prof.append([float(zq), d])
    if d <= 1.0: sets.append([r.x[0], r.x[1], r.x[2], float(zq), r.x[3]])

def wcurve(M):
    z = M.zg; return z, -1 + np.gradient(np.log(M.de), np.log(1 + z)) / 3

def summary(M, kind):
    z = M.zg; de0 = M.de[0]; s = {}
    s['ratio'] = {str(zz): float(np.interp(zz, z, M.de) / de0) for zz in (1, 1.5, 2, 2.5, 3)}
    if kind != 'lcdm':
        z, w = wcurve(M); s['w0'] = float(w[0]); s['w_z1'] = float(np.interp(1, z, w))
        s['z_cross'] = [float(z[i]) for i in range(1, 600) if (w[i - 1] + 1) * (w[i] + 1) < 0]
    rd = M.rd(); zl = 2.33
    s['DH_rd'] = float(C / (100 * M.h * M.Ei(zl)) / rd); s['DM_rd'] = float(M.chi(zl) / rd)
    s['pull_DH'] = (s['DH_rd'] - 8.631545674846294) / 0.10106245; s['pull_DM'] = (s['DM_rd'] - 38.988973961958784) / 0.53168203
    return s

out = dict(profile=prof, envelope_n=len(sets))
env = [summary(make(p, 'QCD'), 'qcd') for p in sets]
out['QCD_best'] = env[0]
for key in ('1', '1.5', '2', '2.5', '3'):
    v = [e['ratio'][key] for e in env]; out.setdefault('QCD_env_ratio', {})[key] = [min(v), max(v)]
zx = [e['z_cross'][0] for e in env if e['z_cross']]; out['QCD_env_zcross'] = [min(zx), max(zx)]
out['QCD_env_w0'] = [min(e['w0'] for e in env), max(e['w0'] for e in env)]
out['LCDM'] = summary(Model('lcdm', base['lcdm']['x']), 'lcdm')
out['CPL'] = summary(Model('cpl', base['cpl']['x']), 'cpl')
L, Q = out['LCDM'], out['QCD_best']
sep = dict(DH_pct=100 * (Q['DH_rd'] / L['DH_rd'] - 1), DM_pct=100 * (Q['DM_rd'] / L['DM_rd'] - 1))
sep['DH_env_pct'] = [100 * (min(e['DH_rd'] for e in env) / L['DH_rd'] - 1), 100 * (max(e['DH_rd'] for e in env) / L['DH_rd'] - 1)]
sep['sigma_needed_DH_pct'] = abs(sep['DH_pct']) / 3; sep['sigma_needed_DM_pct'] = abs(sep['DM_pct']) / 3
sep['in_DR2_sigma_DH'] = sep['DH_pct'] / 1.1708; sep['in_DR2_sigma_DM'] = sep['DM_pct'] / 1.3637
out['F3'] = sep
out['F3_expectation_met'] = bool(abs(sep['DH_pct']) < 1 and abs(sep['DM_pct']) < 1 and max(sep['sigma_needed_DH_pct'], sep['sigma_needed_DM_pct']) < 0.35)
out['K1_line'] = dict(rho_ratio_z25_max=out['QCD_env_ratio']['2.5'][1])
out['K3_line'] = dict(z_cross_range=out['QCD_env_zcross'], w0_range=out['QCD_env_w0'])
print(json.dumps(out, indent=1))
json.dump(out, open('qcdfade.json', 'w'), indent=1)
