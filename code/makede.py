"""v309 (see makede_predeclared.md): dark energy proportional to cumulative cosmic particle-making (star-formation history)."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid, quad
from scipy.interpolate import interp1d
from cosmo import Model, C
psi = lambda z: 0.015 * (1 + z)**2.7 / (1 + ((1 + z) / 2.9)**5.6)     # Madau & Dickinson 2014
def Fstar_grid(z, Om=0.31):
    Hs = lambda zz: np.sqrt(Om * (1 + zz)**3 + 1 - Om)
    f = lambda zz: psi(zz) / ((1 + zz) * Hs(zz))
    tot = quad(f, 0, 30, limit=200)[0]
    zz = np.linspace(0, 30, 3001); inner = np.array([quad(f, a, 30, limit=200)[0] for a in zz]) / tot
    return interp1d(zz, inner, bounds_error=False, fill_value=0.0)
F = Fstar_grid(np.array([0.0]))
def make(p, variant):
    if variant == 'M1': h, ob, oc = p; f0 = 0.0
    else: h, ob, oc, f0 = p
    M = Model('lcdm', [h, ob, oc])
    if not (0 <= f0 <= 1): M.ok = False; return M
    Om, Or = M.Om, M.Or; z = M.zg; X = Om * (1 + z)**3 + Or * (1 + z)**4; Ode = 1 - Om - Or
    de = Ode * (f0 + (1 - f0) * F(z)); E = np.sqrt(X + de)
    M.E = E; chi = cumulative_trapezoid(1 / E, z, initial=0) * C / (100 * h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, E, kind='cubic'); return M
def chi2(p, v):
    try:
        M = make(p, v); return M.chi2(('bao', 'cmb', 'sn')) if M.ok else 1e10
    except Exception:
        return 1e10
base = json.load(open('zas_baselines.json')); L = base['lcdm']['chi2']; x0 = base['lcdm']['x']
opt = dict(maxiter=20000, xatol=1e-7, fatol=1e-6)
out = {'F_star': {str(z): float(F(z)) for z in (0.5, 1, 2, 2.5, 3)}}
r1 = minimize(chi2, x0, args=('M1',), method='Nelder-Mead', options=opt); r1 = minimize(chi2, r1.x, args=('M1',), method='Nelder-Mead', options=opt)
M = make(r1.x, 'M1')
out['M1'] = dict(x=list(map(float, r1.x)), chi2=float(r1.fun), delta_chi2=float(r1.fun - L),
                 parts=dict(bao=float(M.chi2_bao()), cmb=float(M.chi2_cmb()), sn=float(M.chi2_sn())))
best = None
for f0 in (0.2, 0.5, 0.8, 0.95):
    r = minimize(chi2, list(x0) + [f0], args=('M2',), method='Nelder-Mead', options=opt)
    if best is None or r.fun < best.fun: best = r
best = minimize(chi2, best.x, args=('M2',), method='Nelder-Mead', options=opt)
out['M2'] = dict(x=list(map(float, best.x)), f0=float(best.x[3]), chi2=float(best.fun), delta_chi2=float(best.fun - L))
# profile in f0 for the 2-sigma limit on the growing share
prof = []
for f0 in np.linspace(0.5, 1.0, 11):
    g = lambda q: chi2([q[0], q[1], q[2], f0], 'M2')
    r = minimize(g, best.x[:3], method='Nelder-Mead', options=opt); prof.append([float(f0), float(r.fun - best.fun)])
out['M2_profile'] = prof
ok = [f for f, d in prof if d <= 4.0]; out['growing_share_2sigma_max'] = float(1 - min(ok)) if ok else None
out['P1'] = bool(out['M1']['delta_chi2'] <= 0); out['M1_killed_3sigma'] = bool(out['M1']['delta_chi2'] >= 9)
out['P2'] = bool(out['M2']['f0'] < 0.9 and out['M2']['delta_chi2'] <= -4)
out['energy_multiplier'] = 0.69 / 5e-6; out['QCD_v283_delta_chi2'] = -7.89
json.dump(out, open('makede.json', 'w'), indent=1); print(json.dumps(out, indent=1))
