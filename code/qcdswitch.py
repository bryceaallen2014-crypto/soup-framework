"""v285 (see qcdswitch_predeclared.md): zero-parameter QCD dark-energy switches.
S1: beta = 1/(1 + eps H/Hbar) (Schwinger-model adiabatic factor); S2: beta = max(0, 1 - 2 eps/3); eps = -dlnH/dlna.
IMPLEMENTATION NOTE (deviation from the pre-registration, recorded): the planned fixed-point iteration on E is unstable (E^2 - X loses
all digits at high z). Exact reformulation for rho = rho_DE/rho_crit0, x = ln a, E^2 = X + rho, rho = b E beta, b = Hbar/H0:
  S1: d rho/dx = 2 b E - 2 E^2 b^2 / rho + 3 Om a^-3 + 4 Or a^-4
  S2: d rho/dx = 3 rho (E/b - 1) + Or a^-4   (while beta > 0; rho = 0 before switch-on)
Both are first-order ODEs with rho(0) = 1 - Om - Or (flatness): b is NOT fixed by flatness (each b gives a solution backward), so each
switch carries ONE free parameter (Hbar), not zero. Graded with the pre-registered delta chi2 thresholds; delta AIC = delta chi2 + 2."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C

def solve(Om, Or, b, v, z):
    Ode = 1 - Om - Or
    def rhs(x, y):
        a = np.exp(x); r = y[0]; X = Om / a**3 + Or / a**4; E = np.sqrt(X + max(r, 0))
        if v == 'S1': return [2 * b * E - 2 * E * E * b * b / max(r, 1e-300) + 3 * Om / a**3 + 4 * Or / a**4]
        return [3 * r * (E / b - 1) + Or / a**4]
    def zero(x, y): return y[0] - 1e-12
    zero.terminal = True
    def bhi(x, y):
        a = np.exp(x); E = np.sqrt(Om / a**3 + Or / a**4 + max(y[0], 0)); return y[0] / (b * E) - 1.0 - 1e-9
    bhi.terminal = True
    xs = -np.log(1 + z)
    s = solve_ivp(rhs, [0, xs[-1]], [Ode], method='Radau', rtol=1e-9, atol=1e-14, events=[zero, bhi], dense_output=True)
    if s.t_events[1].size: return None, 'beta>1'
    xend = s.t[-1]; r = np.where(xs >= xend, s.sol(np.maximum(xs, xend))[0], 0.0)
    if v == 'S1' and s.status == 1: return None, 'rho->0'
    return np.clip(r, 0, None), 'ok' if s.status == 0 else 'switch-on'

def make(p, v):
    h, ob, oc, b = p; M = Model('lcdm', [h, ob, oc]); z = M.zg
    if not (0.05 < b < 20): M.ok = False; return M
    r, st = solve(M.Om, M.Or, b, v, z)
    if r is None: M.ok = False; M.status = st; return M
    E = np.sqrt(M.Om * (1 + z)**3 + M.Or * (1 + z)**4 + r)
    M.E, M.de, M.b, M.status = E, r, b, st; M.beta = r / (b * E)
    chi = cumulative_trapezoid(1 / E, z, initial=0) * C / (100 * h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, E, kind='cubic'); return M

def chi2(p, v):
    try:
        M = make(p, v); return M.chi2(('bao', 'cmb', 'sn')) if M.ok else 1e10
    except Exception: return 1e10

if __name__ == '__main__':
    base = json.load(open('zas_baselines.json')); L = base['lcdm']['chi2']; x0 = base['lcdm']['x']; LOG = -7.887550800021927
    opt = dict(xatol=1e-8, fatol=1e-6, maxiter=3000, maxfev=4000)
    out = {}
    for v in ('S1', 'S2'):
        scan = []
        for b in (0.6, 0.75, 0.9, 1.1, 1.4, 2.0, 3.0, 5.0):
            scan.append((chi2(x0 + [b], v), b))
        scan.sort(); print(v, 'scan', [(round(c, 2), b) for c, b in scan], flush=True)
        best = None
        for c, b in scan[:3]:
            if c >= 1e9: continue
            r = minimize(chi2, x0 + [b], args=(v,), method='Nelder-Mead', options=opt)
            if best is None or r.fun < best.fun: best = r
        if best is None: out[v] = dict(grade='NO SOLUTION'); continue
        best = minimize(chi2, best.x, args=(v,), method='Nelder-Mead', options=opt)
        M = make(best.x, v); z = M.zg
        w = -1 + np.gradient(np.log(np.maximum(M.de, 1e-300)), np.log(1 + z)) / 3
        on = M.de > 1e-10 * M.de[0]
        zc = [float(z[i]) for i in range(1, 600) if on[i] and (w[i - 1] + 1) * (w[i] + 1) < 0]
        half = M.beta[0] / 2; zh = float(z[np.argmax(M.beta < half)]) if np.any(M.beta < half) else None
        d = float(best.fun - L)
        o = dict(x=list(map(float, best.x)), chi2=float(best.fun), delta_chi2=d, delta_AIC=d + 2, gap_to_logistic=float(d - LOG),
                 grade='PASS' if d <= -4 else ('EXCLUDED' if d >= 9 else 'INCONCLUSIVE'), status=M.status,
                 parts=dict(bao=float(M.chi2_bao()), cmb=float(M.chi2_cmb()), sn=float(M.chi2_sn())),
                 beta0=float(M.beta[0]), Hbar=float(best.x[3] * 100 * best.x[0]), z_half=zh,
                 z_switch_on=float(z[np.argmax(~on)]) if np.any(~on) else None,
                 w0=float(w[0]), w_z1=float(np.interp(1, z, w)), phantom_crossings_z=zc,
                 ratio={str(k): float(np.interp(k, z, M.de) / M.de[0]) for k in (1, 2, 2.5, 3, 10)},
                 K1_ok=bool(np.interp(2.5, z, M.de) / M.de[0] <= 0.5948))
        if v == 'S1':   # forward instability: log10 of growth factor of a perturbation from z = 1100 to 0
            k = 2 * M.E**2 * best.x[3]**2 / np.maximum(M.de, 1e-300); sel = z <= 1100
            o['forward_growth_log10'] = float(-np.trapezoid(k[sel], np.log(1 / (1 + z[sel]))) / np.log(10))
        out[v] = o; print(v, json.dumps(o), flush=True)
    for name in ('lcdm',):
        M = Model('lcdm', x0); z = M.zg; eps = np.gradient(np.log(M.E), np.log(1 + z)); out['z_acc_LCDM'] = float(np.interp(1, eps[:600], z[:600]))
    import importlib.util
    spec = importlib.util.spec_from_file_location('l', 'qcdde2_lib.py'); l = importlib.util.module_from_spec(spec); spec.loader.exec_module(l)
    q = json.load(open('qcdde2.json')); Ml = l.make(q['QCD']['x'], 'QCD'); z = Ml.zg
    eps = np.gradient(np.log(Ml.E), np.log(1 + z)); out['z_acc_logistic'] = float(np.interp(1, eps[:600], z[:600]))
    print('z_acc', out['z_acc_LCDM'], out['z_acc_logistic'])
    json.dump(out, open('qcdswitch.json', 'w'), indent=1)
