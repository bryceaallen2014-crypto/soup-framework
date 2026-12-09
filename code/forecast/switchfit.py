import json, numpy as np, warnings; warnings.filterwarnings('ignore')
import lyapatch, drivers, quick3, joint as J
from scipy.optimize import minimize
from scipy.special import erfc
FC0 = float(erfc(1.686 / (np.sqrt(2) * drivers.SIG8M)))
_bg = J.bg_funcs
def bg_screened(kind, M, h, wb, wc):
    f = _bg(kind, M, h, wb, wc)
    if kind != 'flag': return f
    xs, S = drivers.drive_table('c', M.Om, M.Or); Oce = M.Oce
    def g(a):
        b = list(f(a)); u_a3 = b[1]; fc = FC0 * np.interp(np.log(a), xs, S)
        b[1] = (Oce / a**3) + (u_a3 - Oce / a**3) * (1 - fc); return tuple(b)
    return g
J.bg_funcs = bg_screened
const = minimize(lambda p: quick3.chi('lcdm', p), [0.68, 0.12], method='Nelder-Mead').fun
def fit(free):
    best = None
    for k0 in [1.2, 1.78, 2.4, 3.0, 3.6]:
        x0 = [0.68, 0.1205, k0] + ([np.log(3.66)] if free else [])
        f = (lambda p: quick3.chi('c', [p[0], p[1], p[2], float(np.exp(p[3]))])) if free else (lambda p: quick3.chi('c', [p[0], p[1], p[2], 3.657]))
        r = minimize(f, x0, method='Nelder-Mead', options={'xatol': 1e-5, 'fatol': 1e-4, 'maxiter': 800})
        if best is None or r.fun < best.fun: best = r
    return best
a = fit(False); b = fit(True)
out = dict(FC0=FC0, constant=float(const), tau_fixed=dict(chi2=float(a.fun), dchi2=float(a.fun - const), k=float(np.exp(a.x[2]))),
           tau_free=dict(chi2=float(b.fun), dchi2=float(b.fun - const), k=float(np.exp(b.x[2])), tau=float(np.exp(b.x[3]))))
M = quick3.model('c', [a.x[0], a.x[1], a.x[2], 3.657]); xs, S = drivers.drive_table('c', M.Om, M.Or)
out['mu_eff'] = {str(z): float(1 + ((M.Ob_ + M.s.sol(np.log(1/(1+z)))[3]) / (M.Ob_ + M.Oce) - 1) * (1 - FC0 * np.interp(np.log(1/(1+z)), xs, S))) for z in [0, 0.3, 0.57, 1, 1.4, 2]}
out['verdict'] = 'survives' if out['tau_fixed']['dchi2'] <= -6 else ('fails' if out['tau_fixed']['dchi2'] > -4 else 'weakened')
print(json.dumps(out, indent=1)); json.dump(out, open('switch.json', 'w'), indent=1)
