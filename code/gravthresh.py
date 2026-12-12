"""v327 (see gravthresh_predeclared.md): tension switching on as mean matter density falls below a threshold."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C
def make(p):
    h, ob, oc, zth, n = p
    M = Model('lcdm', [h, ob, oc])
    if not (0.1 <= zth <= 6 and 0.5 <= n <= 20): M.ok = False; return M
    z = M.zg; Ode0 = 1 - M.Om - M.Or
    lr = 3 * n * (np.log1p(z) - np.log1p(zth))                        # n ln(rho_m/rho_th)
    S = 1 / (1 + np.exp(np.clip(lr, -700, 700))); S0 = 1 / (1 + np.exp(-3 * n * np.log1p(zth)))
    de = Ode0 * S / S0
    X = M.Om * (1 + z)**3 + M.Or * (1 + z)**4; E = np.sqrt(X + de)
    M.de = de; M.E = E
    chi = cumulative_trapezoid(1 / E, z, initial=0) * C / (100 * h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, E, kind='cubic'); return M
def chi2(p):
    try:
        M = make(p); return M.chi2(('bao', 'cmb', 'sn')) if M.ok else 1e10
    except Exception: return 1e10
base = json.load(open('zas_baselines.json')); L = base['lcdm']['chi2']; x0 = base['lcdm']['x']
best = None
for zth in (0.3, 0.7, 1.2, 2.0, 3.5):
    for n in (1, 3, 8):
        r = minimize(chi2, list(x0) + [zth, n], method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-7, fatol=1e-6))
        if best is None or r.fun < best.fun: best = r
best = minimize(chi2, best.x, method='Nelder-Mead', options=dict(maxiter=6000, xatol=1e-8, fatol=1e-7))
M = make(best.x); zz = M.zg; d = float(best.fun - L)
de = M.de; lnde = np.log(de); w = -1 - np.gradient(lnde, np.log1p(zz)) / 3 * -1   # w = -1 + (1/3) dln rho/dln(1+z)
w = -1 + np.gradient(lnde, np.log1p(zz)) / 3
rho_th_over_crit = M.Om * (1 + best.x[3])**3
out = dict(z_th=float(best.x[3]), n=float(best.x[4]), delta_chi2=d, delta_AIC=d + 4, T1=bool(d + 4 <= -2),
           rho_th_over_today_critical=float(rho_th_over_crit),
           rho_ratio={str(z): float(np.interp(z, zz, de) / de[0]) for z in (0.5, 1, 2, 3)}, w_today=float(w[0]), w_z05=float(np.interp(0.5, zz, w)),
           ranking={'QCD': -3.89, 'particle_rate': -3.61, 'dec4': -2.92, 'gravity_threshold': d + 4, 'const_tension_drain': -0.52, 'frozen_relic': -0.09})
json.dump(out, open('gravthresh.json', 'w'), indent=1); print(json.dumps(out, indent=1))
