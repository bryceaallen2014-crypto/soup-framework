"""v325 (see h2h_predeclared.md): head-to-head of drift explanations on identical data."""
import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0, 'step3')
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
import drivers
from cosmo import Model, C
base = json.load(open('zas_baselines.json')); L = base['lcdm']['chi2']; x0 = base['lcdm']['x']
use = ('bao', 'cmb', 'sn')
# D: Dec 4 clumping model
def chiD(p):
    try:
        M = drivers.Drv('c', [p[0], 0.0224, p[1], np.exp(p[2]), p[3]]); return M.chi2(use) if M.ok else 1e10
    except Exception: return 1e10
q3 = json.load(open('step3/q3_c.json'))['x']; bestD = None
for s in (q3, [0.68, 0.12, np.log(3), 2.0], [0.68, 0.12, np.log(15), 5.0]):
    r = minimize(chiD, s, method='Nelder-Mead', options=dict(maxiter=1500, xatol=1e-5, fatol=1e-4))
    if bestD is None or r.fun < bestD.fun: bestD = r
MD = drivers.Drv('c', [bestD.x[0], 0.0224, bestD.x[1], np.exp(bestD.x[2]), bestD.x[3]])
D = dict(delta_chi2=float(bestD.fun - L), x=list(map(float, bestD.x)), dm_loss_pct=float(100 * (MD.Oc0 / MD.Oce - 1)), extra=2)
print('D', D, flush=True)
# E: interacting vacuum
def makeE(p):
    h, ob, oc, xi = p
    M = Model('lcdm', [h, ob, oc]); z = M.zg; a = 1 / (1 + z)
    Ob = (ob + 0.000645) / h**2; Oc = oc / h**2; Or = M.Or; Ode = 1 - Ob - Oc - Or
    rc = Oc * a**-(3 + xi); rde = Ode - xi * Oc * (a**-(3 + xi) - 1) / (3 + xi)
    E2 = Or * (1 + z)**4 + Ob * (1 + z)**3 + rc + rde
    if np.any(E2 <= 0): M.ok = False; return M
    M.de = rde + rc - Oc * (1 + z)**3; M.E = np.sqrt(E2)
    chi = cumulative_trapezoid(1 / M.E, z, initial=0) * C / (100 * h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, M.E, kind='cubic'); M._rde = rde; return M
def chiE(p):
    try:
        M = makeE(p); return M.chi2(use) if M.ok else 1e10
    except Exception: return 1e10
bestE = None
for xi in (-0.1, -0.02, 0.02, 0.1):
    r = minimize(chiE, list(x0) + [xi], method='Nelder-Mead', options=dict(maxiter=3000, xatol=1e-7, fatol=1e-5))
    if bestE is None or r.fun < bestE.fun: bestE = r
ME = makeE(bestE.x); zz = ME.zg
E = dict(delta_chi2=float(bestE.fun - L), xi=float(bestE.x[3]), flow='dark matter -> tension' if bestE.x[3] > 0 else 'tension -> dark matter',
         rho_de_ratio={str(z): float(np.interp(z, zz, ME._rde) / ME._rde[0]) for z in (0.5, 1, 2, 3)},
         de_negative_before_z3=bool(np.any(ME._rde[zz <= 3] < 0)), extra=1)
print('E', E, flush=True)
res = {'B_QCD': dict(delta_chi2=-7.89, extra=2), 'C_particle_rate': dict(delta_chi2=-7.61, extra=2), 'D_dec4_clumping_drain': D, 'E_const_tension_drain': E}
for k, v in res.items(): v['delta_AIC'] = v['delta_chi2'] + 2 * v['extra']
rank = sorted(res, key=lambda k: res[k]['delta_AIC'])
bestBCD = min(res[k]['delta_AIC'] for k in ('B_QCD', 'C_particle_rate', 'D_dec4_clumping_drain'))
out = dict(models=res, ranking_by_AIC=rank, H2=bool(res['E_const_tension_drain']['delta_AIC'] <= bestBCD + 2))
json.dump(out, open('h2h.json', 'w'), indent=1); print(json.dumps(out, indent=1))
