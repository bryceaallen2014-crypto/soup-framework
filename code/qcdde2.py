"""v283 (see qcdde2_predeclared.md): Zhitnitsky refined QCD dark energy (arXiv 2606.20036) vs DESI DR2 + Planck + Pantheon+.
rho_DE = 3 Hbar H beta(z)/(8 pi G), beta logistic with beta(-1) = 1. Control: rho_DE = rho_0 beta(z)/beta(0)."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C

def beta(z, zq, dz):
    A = 1 + np.exp((-1 - zq) / dz)
    return A / (1 + np.exp(np.clip((z - zq) / dz, -700, 700)))

def make(p, variant):
    h, ob, oc, zq, dz = p
    M = Model('lcdm', [h, ob, oc])
    if not (0 < zq < 3 and 0.01 <= dz <= 3):
        M.ok = False; return M
    Om, Or = M.Om, M.Or; z = M.zg; X = Om * (1 + z)**3 + Or * (1 + z)**4
    Ode = 1 - Om - Or; bz = beta(z, zq, dz); b0 = beta(0.0, zq, dz)
    if variant == 'QCD':
        b = Ode / b0                       # Hbar / H0
        E = b * bz / 2 + np.sqrt((b * bz / 2)**2 + X)
        de = b * bz * E; M.Hbar_over_H0 = b
    else:                                  # control: same switch on a constant
        de = Ode * bz / b0
        E = np.sqrt(X + de)
    M.E = E; M.de = de; M.ODE = Ode
    chi = cumulative_trapezoid(1 / E, z, initial=0) * C / (100 * h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, E, kind='cubic')
    return M

def chi2(p, v):
    try:
        M = make(p, v); return M.chi2(('bao', 'cmb', 'sn')) if M.ok else 1e10
    except Exception:
        return 1e10

base = json.load(open('zas_baselines.json')); L = base['lcdm']['chi2']; CPL = base['cpl']['chi2']; x0 = base['lcdm']['x']
opt = dict(xatol=1e-8, fatol=1e-6, maxiter=8000, maxfev=12000)
out = {}
for v in ('QCD', 'control'):
    best = None
    for zq in (0.3, 0.7, 1.2, 2.0):
        for dz in (0.2, 0.8, 2.0):
            r = minimize(chi2, x0 + [zq, dz], args=(v,), method='Nelder-Mead', options=opt)
            if best is None or r.fun < best.fun: best = r
    for _ in range(2):
        best = minimize(chi2, best.x, args=(v,), method='Nelder-Mead', options=opt)
    M = make(best.x, v); z = M.zg
    w = -1 + np.gradient(np.log(M.de), np.log(1 + z)) / 3
    zc = [float(z[i]) for i in range(1, 600) if (w[i - 1] + 1) * (w[i] + 1) < 0]
    d = float(best.fun - L)
    out[v] = dict(x=list(map(float, best.x)), chi2=float(best.fun), delta_chi2=d, delta_AIC=d + 4, minus_CPL=float(best.fun - CPL),
                  parts=dict(bao=float(M.chi2_bao()), cmb=float(M.chi2_cmb()), sn=float(M.chi2_sn())),
                  w0=float(w[0]), w_z05=float(np.interp(.5, z, w)), w_z1=float(np.interp(1, z, w)), w_z2=float(np.interp(2, z, w)),
                  phantom_crossings_z=zc, DE_ratio_z1=float(np.interp(1, z, M.de) / M.ODE), DE_ratio_z3=float(np.interp(3, z, M.de) / M.ODE))
    if v == 'QCD':
        out[v]['Hbar_kms_Mpc'] = float(M.Hbar_over_H0 * 100 * best.x[0])
        out[v]['A_q'] = float(1 + np.exp((-1 - best.x[3]) / best.x[4]))
    print(v, json.dumps(out[v]))

# profile in z_q (QCD) to give a rough 1-sigma range for comparison with the paper
prof = []
for zq in np.linspace(0.2, 2.0, 19):
    f = lambda q: chi2([q[0], q[1], q[2], zq, q[3]], 'QCD')
    xs = out['QCD']['x']; r = minimize(f, [xs[0], xs[1], xs[2], xs[4]], method='Nelder-Mead', options=opt)
    prof.append([float(zq), float(r.fun - out['QCD']['chi2'])])
out['QCD']['profile_zq'] = prof
ok = [p[0] for p in prof if p[1] <= 1.0]; out['QCD']['zq_1sigma_grid'] = [min(ok), max(ok)] if ok else None

# Q1 grade
d = out['QCD']['delta_chi2']
out['Q1'] = 'PASS' if d <= -4 else ('EXCLUDED' if d >= 9 else 'INCONCLUSIVE')
dq = out['QCD']['chi2'] - out['control']['chi2']
out['Q2'] = dict(QCD_minus_control=float(dq), carries_weight=bool(dq <= -4), QCD_minus_CPL=out['QCD']['minus_CPL'],
                 as_good_as_CPL=bool(abs(out['QCD']['minus_CPL']) <= 2))
# Q3 size: Hbar = c_H (8 pi G / 3) Lambda^3, natural units GeV
Mpl = 1.22089e19; Hbar_GeV = out['QCD']['Hbar_kms_Mpc'] / 100 * 2.1332e-42
q3 = {}
for Lq in (0.1, 0.2):
    cH = Hbar_GeV / (8 * np.pi / (3 * Mpl**2) * Lq**3)
    q3[f'Lambda_{int(Lq*1000)}MeV'] = dict(c_H=float(cH), cbar_H=float(cH / 0.05))
q3['grade'] = 'PASS' if 0.1 <= q3['Lambda_100MeV']['cbar_H'] <= 10 else 'FAIL'
out['Q3'] = q3
out['paper'] = dict(delta_chi2_CMBSPA_PP_DESI=-10.84, cpl_same=-11.00, zq='0.68 +0.31 -0.14', dzq='0.82 +0.13 -0.18', Hbar=58.8)
print(json.dumps({k: out[k] for k in ('Q1', 'Q2', 'Q3')}, indent=1)); print(out['QCD']['zq_1sigma_grid'])
json.dump(out, open('qcdde2.json', 'w'), indent=1)
