"""Model-free dark-energy reconstruction: rho_DE(z)/rho_DE(0) at nodes z = 0.5, 1, 1.5, 2, 3 (linear in z between,
held at the z = 3 value above). Fast likelihood: compressed CMB + DESI DR2 BAO + Pantheon+ + growth (fs8, S8).
Profiles the z = 2 node; compares constant DE and the soup model's own node values.
usage: python recon.py [bao_scale]   (bao_scale < 1 shrinks the BAO covariance: forecast mode, data replaced by a mock)"""
import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
import drivers, cosmo, calib2, quick3, joint as J
from scipy.interpolate import interp1d
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import minimize
ZN = np.array([0, 0.5, 1.0, 1.5, 2.0, 3.0])
class Binned(cosmo.Model):
    def __init__(self, h, wc, nodes):
        super().__init__('lcdm', [h, 0.0224, wc])
        if np.any(np.array(nodes) < 0): self.ok = False; return
        f = np.interp(self.zg, ZN, np.concatenate([[1.0], nodes]))
        self.de = self.ODE * f; z = self.zg
        self.E = np.sqrt(self.Or * (1 + z)**4 + self.Om * (1 + z)**3 + self.de)
        chi = cumulative_trapezoid(1 / self.E, z, initial=0) * cosmo.C / (100 * h)
        self.chi = interp1d(z, chi, kind='cubic'); self.Ei = interp1d(z, self.E, kind='cubic')
def gchi2(M, h, wc):
    g = calib2.gshape('pipe', M, h, 0.0224, wc); Ig, dg, A0, SA = quick3.Ig, quick3.dg, quick3.A0, quick3.SA
    P = g @ Ig @ g + 1 / SA**2; q = g @ Ig @ dg + A0 / SA**2; r = dg @ Ig @ dg + A0**2 / SA**2
    return r - q**2 / P
def chi(p, fix2=None):
    h, wc = p[:2]; n = list(p[2:])
    if fix2 is not None: n.insert(3, fix2)
    try:
        M = Binned(h, wc, n)
        if not M.ok: return 1e9
        return M.chi2() + gchi2(M, h, wc)
    except Exception: return 1e9
def fit(fix2=None, x0=None):
    n0 = [1.0, 1.0, 1.0, 1.0] if fix2 is not None else [1.0, 1.0, 1.0, 1.0, 1.0]
    x0 = x0 or [0.68, 0.12] + n0; best = None
    for jit in [0, 0.1, -0.1]:
        s = list(x0[:2]) + [v * (1 + jit) for v in x0[2:]]
        r = minimize(lambda p: chi(p, fix2), s, method='Nelder-Mead', options={'xatol': 1e-4, 'fatol': 1e-3, 'maxiter': 4000, 'maxfev': 4000})
        if best is None or r.fun < best.fun: best = r
    return best
if __name__ == '__main__':
    out = {}
    lcdm = minimize(lambda p: chi(list(p) + [1, 1, 1, 1, 1]), [0.68, 0.12], method='Nelder-Mead'); out['constant'] = dict(chi2=float(lcdm.fun))
    soup = json.load(open('/home/claude/work/de_history.json')); sn = np.interp(ZN[1:], soup['z'], soup['de']).tolist()
    sm = minimize(lambda p: chi(list(p) + sn), [0.68, 0.12], method='Nelder-Mead'); out['soup_shape'] = dict(chi2=float(sm.fun), nodes=sn)
    b = fit(); out['free'] = dict(chi2=float(b.fun), x=b.x.tolist(), nodes=b.x[2:].tolist())
    print(json.dumps(out), flush=True)
    prof = []
    for f2 in [0.0, 0.2, 0.35, 0.45, 0.6, 0.8, 1.0, 1.25, 1.5, 2.0]:
        r = fit(f2); prof.append(dict(f2=f2, chi2=float(r.fun), dchi2=float(r.fun - b.fun))); print(json.dumps(prof[-1]), flush=True)
    out['profile_z2'] = prof; json.dump(out, open('/home/claude/work/recon.json', 'w'), indent=1); print('DONE')
