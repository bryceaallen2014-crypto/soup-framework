"""v312 (see pushout_predeclared.md): reversed EX2 - medium pushed out of clumps; dark energy may go negative at z > 1."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C
src = open('bunchsign.py').read().split('taus = [')[0]
ns = {}; exec(src, ns)
tg, zg, Hg, D, t, dt = ns['tg'], ns['zg'], ns['Hg'], ns['D'], ns['t'], ns['dt']
from scipy.special import erfc
def shape(tau, sigma0=5.69):
    f = erfc(1.686 / (np.sqrt(2) * sigma0 * np.interp(tg, t, D)))
    a = np.exp(-dt / tau); fl = np.empty_like(f); fl[0] = f[0]
    for i in range(1, len(f)): fl[i] = fl[i - 1] * a + f[i] * (1 - a)
    p = -np.gradient(np.gradient(fl, dt), dt); rho = np.zeros_like(p)
    for i in range(1, len(p)): rho[i] = rho[i - 1] + dt * (-3 * Hg[i - 1] * (rho[i - 1] + p[i - 1]))
    if rho[-1] >= 0: return None, None            # would need A > 0 (dragged in): excluded here
    G = rho / rho[-1]; w0 = p[-25] / rho[-25]
    zz = zg[::-1]; GG = G[::-1]
    return interp1d(np.concatenate([zz, [31, 2000]]), np.concatenate([GG, [0, 0]]), bounds_error=False, fill_value=0.0), float(w0)
def make(p, Gf):
    if len(p) == 3: h, ob, oc = p; f0 = 0.0
    else: h, ob, oc, f0 = p
    M = Model('lcdm', [h, ob, oc])
    if not 0 <= f0 <= 1: M.ok = False; return M
    z = M.zg; X = M.Om * (1 + z)**3 + M.Or * (1 + z)**4; Ode = 1 - M.Om - M.Or
    de = Ode * (f0 + (1 - f0) * Gf(z)); E2 = X + de
    if np.any(E2 <= 0): M.ok = False; return M
    E = np.sqrt(E2); M.E = E; chi = cumulative_trapezoid(1 / E, z, initial=0) * C / (100 * h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, E, kind='cubic'); return M
def chi2(p, Gf):
    try:
        M = make(p, Gf); return M.chi2(('bao', 'cmb', 'sn')) if M.ok else 1e10
    except Exception:
        return 1e10
base = json.load(open('zas_baselines.json')); L = base['lcdm']['chi2']; x0 = base['lcdm']['x']
opt = dict(maxiter=4000, xatol=1e-6, fatol=1e-5)
out = {'P1': {}, 'P2': {}}
for tau in (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20):
    Gf, w0 = shape(tau)
    if Gf is None: out['P1'][str(tau)] = 'excluded (needs A > 0)'; continue
    r1 = minimize(lambda q: chi2(q, Gf), x0, method='Nelder-Mead', options=opt)
    best2 = None
    for f0 in (0.3, 0.6, 0.85):
        r = minimize(lambda q: chi2(q, Gf), list(x0) + [f0], method='Nelder-Mead', options=opt)
        if best2 is None or r.fun < best2.fun: best2 = r
    out['P1'][str(tau)] = dict(delta_chi2=float(r1.fun - L), w0=w0, ratio={str(z): float(Gf(z)) for z in (0.5, 1, 2, 3)})
    out['P2'][str(tau)] = dict(delta_chi2=float(best2.fun - L), f0=float(best2.x[3]))
    print(tau, out['P1'][str(tau)]['delta_chi2'], w0, out['P2'][str(tau)], flush=True)
p1 = {k: v for k, v in out['P1'].items() if isinstance(v, dict)}
b1 = min(p1, key=lambda k: p1[k]['delta_chi2']); b2 = min(out['P2'], key=lambda k: out['P2'][k]['delta_chi2'])
out['P1_best'] = dict(tau=float(b1), **p1[b1]); out['P2_best'] = dict(tau=float(b2), **out['P2'][b2])
out['B1'] = bool(p1[b1]['delta_chi2'] <= 0); out['P1_killed'] = bool(all(v['delta_chi2'] >= 9 for v in p1.values()))
out['B2'] = bool(out['P2'][b2]['delta_chi2'] <= -4 and 1 - out['P2'][b2]['f0'] >= 0.1)
json.dump(out, open('pushout.json', 'w'), indent=1); print(json.dumps({k: out[k] for k in ('P1_best', 'P2_best', 'B1', 'P1_killed', 'B2')}, indent=1))
