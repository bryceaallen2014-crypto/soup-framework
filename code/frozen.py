"""v326 (see frozen_predeclared.md): Scherrer-Sen thawing quintessence (one parameter w0) vs DESI DR2 + Planck + Pantheon+."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C
def F(x): s = np.sqrt(x); return 1 / s - (1 / x - 1) * np.arctanh(s)
def make(p):
    h, ob, oc, w0 = p
    M = Model('lcdm', [h, ob, oc])
    if not (-1 <= w0 <= -0.5): M.ok = False; return M
    z = M.zg; a = 1 / (1 + z); Ode0 = 1 - M.Om - M.Or
    Om_a = 1 / (1 + (1 / Ode0 - 1) * a**-3)
    w = -1 + (1 + w0) * (F(Om_a) / F(Ode0))**2
    lna = np.log(a); I = cumulative_trapezoid((1 + w), lna, initial=0)        # Int_0^{ln a}(1+w) dln a  (negative direction)
    de = Ode0 * np.exp(-3 * I)
    X = M.Om * (1 + z)**3 + M.Or * (1 + z)**4; E = np.sqrt(X + de)
    M.de = de; M.E = E; M.w = w
    chi = cumulative_trapezoid(1 / E, z, initial=0) * C / (100 * h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, E, kind='cubic'); return M
def chi2(p):
    try:
        M = make(p); return M.chi2(('bao', 'cmb', 'sn')) if M.ok else 1e10
    except Exception: return 1e10
base = json.load(open('zas_baselines.json')); L = base['lcdm']['chi2']; x0 = base['lcdm']['x']
best = None
for w0 in (-0.98, -0.9, -0.8, -0.7):
    r = minimize(chi2, list(x0) + [w0], method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-7, fatol=1e-6))
    if best is None or r.fun < best.fun: best = r
M = make(best.x); zz = M.zg
prof = []
for w0 in (-1.0, -0.95, -0.9, -0.85, -0.8, -0.75, -0.7):
    r = minimize(lambda q: chi2(list(q) + [w0]), best.x[:3], method='Nelder-Mead', options=dict(maxiter=3000, xatol=1e-7, fatol=1e-6))
    prof.append([w0, float(r.fun - L)])
d = float(best.fun - L)
out = dict(w0=float(best.x[3]), delta_chi2=d, delta_AIC=d + 2, R1=bool(d + 2 <= -2), profile_w0=prof,
           rho_ratio={str(z): float(np.interp(z, zz, M.de) / M.de[0]) for z in (0.5, 1, 2, 2.5, 3)},
           w_at={str(z): float(np.interp(z, zz, M.w)) for z in (0, 0.5, 1, 2)},
           ranking_vs_v325={'QCD': -3.89, 'particle_rate': -3.61, 'dec4': -2.92, 'frozen_relic': d + 2, 'const_tension_drain': -0.52})
json.dump(out, open('frozen.json', 'w'), indent=1); print(json.dumps(out, indent=1))
