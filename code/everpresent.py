"""v324 (see everpresent_predeclared.md): Everpresent Lambda Model 2 realizations vs DESI DR2 + Planck (compressed) + Pantheon+."""
import numpy as np, json, time
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C
alpha, mu = 0.8824, 0.9804
lam = np.linspace(np.log(1 / 1201.0), 0.0, 260)
K = alpha**2 * np.exp(-mu * (lam[:, None] - lam[None, :])**2 / 2)
Lc = np.linalg.cholesky(K + 1e-8 * np.eye(len(lam)))
k0 = K[:, -1] / K[-1, -1]
rng = np.random.default_rng(324)
def draw(): return Lc @ rng.normal(size=len(lam))
def make(p, raw):
    h, ob, oc = p
    M = Model('lcdm', [h, ob, oc])
    z = M.zg; X = M.Om * (1 + z)**3 + M.Or * (1 + z)**4; Ode0 = 1 - M.Om - M.Or
    f = raw + k0 * (np.arctanh(Ode0) - raw[-1])               # condition on today's value
    Od = np.tanh(np.interp(np.log(1 / (1 + z)), lam, f))
    E2 = X / (1 - Od); M.de = E2 - X; E = np.sqrt(E2); M.E = E
    chi = cumulative_trapezoid(1 / E, z, initial=0) * C / (100 * h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, E, kind='cubic'); return M
def chi2(p, raw):
    try:
        M = make(p, raw); return M.chi2(('bao', 'cmb', 'sn'))
    except Exception:
        return 1e10
base = json.load(open('zas_baselines.json')); L = base['lcdm']['chi2']; x0 = base['lcdm']['x']
t = time.time(); raws = []; d = []
for i in range(500):
    r = draw(); raws.append(r); d.append(chi2(x0, r) - L)
    if i == 9: print('time per realization', (time.time() - t) / 10, flush=True)
d = np.array(d)
order = np.argsort(d)[:10]; refit = []
for i in order:
    r = minimize(lambda q: chi2(q, raws[i]), x0, method='Nelder-Mead', options=dict(maxiter=1500, xatol=1e-6, fatol=1e-4))
    refit.append(dict(seed_index=int(i), before=float(d[i]), after=float(r.fun - L)))
frac9 = float(np.mean(d <= 9)); med = float(np.median(d))
best = min(refit, key=lambda x: x['after'])
# shape of best realization
Mb = make(minimize(lambda q: chi2(q, raws[best['seed_index']]), x0, method='Nelder-Mead', options=dict(maxiter=1500)).x, raws[best['seed_index']])
zz = Mb.zg; Od_b = (Mb.de / Mb.E**2)
out = dict(n=500, median_delta_chi2=med, quantiles={q: float(np.quantile(d, q)) for q in (0.01, 0.05, 0.25, 0.5)},
           frac_le_9=frac9, frac_le_0=float(np.mean(d <= 0)), E1=bool(med <= 9),
           E3=('VIABLE' if frac9 >= 0.05 else 'DISFAVOURED' if frac9 >= 0.001 else 'EXCLUDED'), E2_best_refit=best, top10=refit,
           best_Ode_at={str(z): float(np.interp(z, zz, Od_b)) for z in (0, 0.5, 1, 2, 3, 1090)})
json.dump(out, open('everpresent.json', 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'top10'}, indent=1))
