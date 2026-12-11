"""v310 (see ratede_predeclared.md): dark energy built at the particle-making rate, relaxing with time constant tau."""
import numpy as np, json
from scipy.optimize import minimize, minimize_scalar
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C
psi = lambda z: 0.015 * (1 + z)**2.7 / (1 + ((1 + z) / 2.9)**5.6)
Om, hf = 0.31, 0.677; H0inv_Gyr = 977.8 / (100 * hf)
zz = np.concatenate([np.linspace(0, 10, 4001), np.linspace(10.01, 40, 600)])
Ez = np.sqrt(Om * (1 + zz)**3 + 1 - Om)
# time since big bang ~ integrate dt = dz / ((1+z) H)
tz = H0inv_Gyr * (cumulative_trapezoid((1 / ((1 + zz) * Ez))[::-1], zz[::-1], initial=0))[::-1] * -1
tz = tz - tz.min()            # t(z=40) = 0 (approximation; star formation negligible there)
order = np.argsort(tz); T = tz[order]; P = psi(zz)[order]
def G(tau):
    tg = np.linspace(0, T[-1], 6000); pg = np.interp(tg, T, P); rho = np.zeros_like(tg); dt = tg[1] - tg[0]; a = np.exp(-dt / tau)
    for i in range(1, len(tg)): rho[i] = rho[i - 1] * a + pg[i] * (1 - a)
    rz = np.interp(tz, tg, rho); return interp1d(zz, rz / rz[0], bounds_error=False, fill_value=0.0)
cache = {}
def Gt(tau):
    k = round(float(np.log(tau)), 3)
    if k not in cache: cache[k] = G(np.exp(k))
    return cache[k]
def make(p, v):
    if v == 'R1': h, ob, oc, lt = p; f0 = 0.0
    else: h, ob, oc, lt, f0 = p
    M = Model('lcdm', [h, ob, oc])
    if not (np.log(0.05) <= lt <= np.log(100) and 0 <= f0 <= 1): M.ok = False; return M
    z = M.zg; X = M.Om * (1 + z)**3 + M.Or * (1 + z)**4; Ode = 1 - M.Om - M.Or
    de = Ode * (f0 + (1 - f0) * Gt(np.exp(lt))(z)); E = np.sqrt(X + de)
    M.E = E; chi = cumulative_trapezoid(1 / E, z, initial=0) * C / (100 * h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, E, kind='cubic'); return M
def chi2(p, v):
    try:
        M = make(p, v); return M.chi2(('bao', 'cmb', 'sn')) if M.ok else 1e10
    except Exception:
        return 1e10
base = json.load(open('zas_baselines.json')); L = base['lcdm']['chi2']; x0 = base['lcdm']['x']
opt = dict(maxiter=4000, xatol=1e-6, fatol=1e-5)
out = {'G_shape': {f'tau={t}': {str(z): float(Gt(t)(z)) for z in (0.5, 1, 2, 3)} for t in (0.3, 1, 3, 10, 30)}}
prof = []
for tau in (0.05, 0.1, 0.3, 1, 2, 3, 5, 10, 20, 50, 100):
    lt = np.log(tau); g = lambda q: chi2(list(q) + [lt], 'R1')
    r = minimize(g, x0, method='Nelder-Mead', options=opt); prof.append([tau, float(r.fun - L)]); print('R1 tau', tau, r.fun - L, flush=True)
out['R1_profile'] = prof; bestR1 = min(prof, key=lambda x: x[1]); out['R1_best'] = dict(tau=bestR1[0], delta_chi2=bestR1[1])
out['Q1'] = bool(bestR1[1] <= 0); out['R1_killed'] = bool(all(d >= 9 for _, d in prof))
best = None
for tau in (0.3, 1, 3, 10):
    for f0 in (0.5, 0.8, 0.95):
        r = minimize(chi2, list(x0) + [np.log(tau), f0], args=('R2',), method='Nelder-Mead', options=opt)
        if best is None or r.fun < best.fun: best = r
best = minimize(chi2, best.x, args=('R2',), method='Nelder-Mead', options=dict(maxiter=8000, xatol=1e-7, fatol=1e-6))
out['R2'] = dict(tau=float(np.exp(best.x[3])), f0=float(best.x[4]), delta_chi2=float(best.fun - L))
# rate share allowed at 2 sigma: profile over f0, minimising over tau and background
prof2 = []
for f0 in (0.6, 0.7, 0.8, 0.9, 0.95):
    bb = None
    for tau in (0.3, 1, 3, 10):
        g = lambda q: chi2([q[0], q[1], q[2], q[3], f0], 'R2')
        r = minimize(g, list(x0) + [np.log(tau)], method='Nelder-Mead', options=opt)
        if bb is None or r.fun < bb: bb = r.fun
    prof2.append([f0, float(bb - L)]); print('R2 f0', f0, bb - L, flush=True)
out['R2_share_profile_vs_LCDM'] = prof2
ok = [f for f, d in prof2 if d - min(0, out['R2']['delta_chi2']) <= 4]; out['rate_share_2sigma_max'] = float(1 - min(ok)) if ok else None
out['Q2'] = bool(out['R2']['delta_chi2'] <= -4 and 1 - out['R2']['f0'] >= 0.1); out['QCD_v283_delta_chi2'] = -7.89
json.dump(out, open('ratede.json', 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'G_shape'}, indent=1))
