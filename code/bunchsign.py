"""v311 (see bunchsign_predeclared.md): sign of the lagged virial pressure of a medium dragged into collapsing haloes."""
import numpy as np, json
from scipy.special import erfc
from scipy.integrate import quad, cumulative_trapezoid
Om, h = 0.31, 0.677; H0 = 1 / (977.8 / (100 * h))        # 1/Gyr
z = np.concatenate([np.linspace(30, 3, 3000), np.linspace(3, 0, 6000)[1:]])
E = np.sqrt(Om * (1 + z)**3 + 1 - Om); H = H0 * E
t = cumulative_trapezoid(-1 / ((1 + z) * H), z, initial=0)            # Gyr since z = 30
def Dlin(zz):
    Ez = lambda x: np.sqrt(Om * (1 + x)**3 + 1 - Om)
    return Ez(zz) * quad(lambda x: (1 + x) / Ez(x)**3, zz, np.inf)[0]
D = np.array([Dlin(x) for x in z]); D /= Dlin(0.0)
tg = np.linspace(t[0], t[-1], 20000); dt = tg[1] - tg[0]
Hg = np.interp(tg, t, H); zg = np.interp(tg, t, z)
def run(tau, sigma0):
    f = erfc(1.686 / (np.sqrt(2) * sigma0 * np.interp(tg, t, D)))
    a = np.exp(-dt / tau); fl = np.empty_like(f); fl[0] = f[0]
    for i in range(1, len(f)): fl[i] = fl[i - 1] * a + f[i] * (1 - a)
    fpp = np.gradient(np.gradient(fl, dt), dt)
    p = -fpp                                              # A = 1 for now
    rho = np.zeros_like(p)
    for i in range(1, len(p)): rho[i] = rho[i - 1] + dt * (-3 * Hg[i - 1] * (rho[i - 1] + p[i - 1]))
    s = 0.69 / rho[-1] if rho[-1] != 0 else np.nan           # A from rho_DE(today) = 0.69 (units of rho_crit, arbitrary scale)
    w0 = p[-25] / rho[-25]
    rz = {str(zz): float(np.interp(zz, zg[::-1], rho[::-1]) / rho[-1]) for zz in (0.5, 1, 2, 3)}
    pos = bool(np.all(rho[zg <= 3] * s > 0)) if s > 0 else False
    return dict(p0_negative=bool(p[-25] < 0 and s > 0), A_positive=bool(s > 0), w0=float(w0), rho_ratio=rz, rho_positive_z_le_3=pos,
                f_today=float(f[-1]), fpp_sign_today=float(np.sign(fpp[-25])))
taus = [0.1, 0.3, 1, 2, 3, 5, 7, 10, 15, 20]
out = {'sigma0_5.69': {str(tau): run(tau, 5.69) for tau in taus}}
for s0 in (3.0, 8.0): out[f'sigma0_{s0}'] = {str(tau): run(tau, s0) for tau in taus}
passing = [tau for tau in taus if (r := out['sigma0_5.69'][str(tau)])['p0_negative'] and -1.3 <= r['w0'] <= -0.6 and r['rho_positive_z_le_3']]
out['K1a'] = any(out['sigma0_5.69'][str(t_)]['p0_negative'] for t_ in taus); out['passing_tau'] = passing; out['K1b'] = bool(passing)
out['verdict'] = 'PASS' if passing else 'FAIL'
json.dump(out, open('bunchsign.json', 'w'), indent=1)
for k in ('sigma0_5.69', 'sigma0_3.0', 'sigma0_8.0'):
    print(k); [print(' tau', tau, {kk: (round(v, 3) if isinstance(v, float) else v) for kk, v in out[k][str(tau)].items() if kk != 'rho_ratio'}, {kk: round(v, 2) for kk, v in out[k][str(tau)]['rho_ratio'].items()}) for tau in taus]
print(out['K1a'], out['passing_tau'], out['verdict'])
