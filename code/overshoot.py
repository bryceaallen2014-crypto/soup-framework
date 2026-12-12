"""v328 (see overshoot_predeclared.md): threshold switch-on driving a damped spring (overshoot and settle)."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid, solve_ivp
from scipy.interpolate import interp1d
from cosmo import Model, C
Om_f, h_f = 0.31, 0.677; H0inv = 977.8 / (100 * h_f)
zf = np.concatenate([np.linspace(0, 10, 3001), np.linspace(10.01, 30, 400)])
Ef = np.sqrt(Om_f * (1 + zf)**3 + 1 - Om_f)
tf = -H0inv * cumulative_trapezoid(1 / ((1 + zf) * Ef), zf, initial=0); tf = tf - tf.min()     # t since z = 30 (Gyr)
o = np.argsort(tf); T_of = tf[o]; Z_of = zf[o]
def shape(zth, T, zeta):
    S = lambda t: 1 / (1 + ((1 + np.interp(t, T_of, Z_of)) / (1 + zth))**6)          # n = 2 in density: (rho_m/rho_th)^2 = ((1+z)/(1+zth))^6
    w = 2 * np.pi / T
    sol = solve_ivp(lambda t, Y: [Y[1], -2 * zeta * w * Y[1] - w**2 * (Y[0] - S(t))], [0, T_of[-1]], [0, 0], dense_output=True, rtol=1e-8, atol=1e-11, max_step=0.05)
    y = sol.sol(T_of)[0]; return interp1d(Z_of, y / y[-1], bounds_error=False, fill_value=0.0), y[-1]
def make(p):
    h, ob, oc, zth, T, zeta = p
    M = Model('lcdm', [h, ob, oc])
    if not (0.1 <= zth <= 6 and 1 <= T <= 40 and 0.05 <= zeta <= 3): M.ok = False; return M
    G, y0 = shape(zth, T, zeta)
    if y0 <= 1e-6: M.ok = False; return M
    z = M.zg; Ode0 = 1 - M.Om - M.Or; de = Ode0 * G(z)
    X = M.Om * (1 + z)**3 + M.Or * (1 + z)**4; E2 = X + de
    if np.any(E2 <= 0): M.ok = False; return M
    M.de = de; M.E = np.sqrt(E2)
    chi = cumulative_trapezoid(1 / M.E, z, initial=0) * C / (100 * h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, M.E, kind='cubic'); return M
def chi2(p):
    try:
        M = make(p); return M.chi2(('bao', 'cmb', 'sn')) if M.ok else 1e10
    except Exception: return 1e10
base = json.load(open('zas_baselines.json')); L = base['lcdm']['chi2']; x0 = base['lcdm']['x']
best = None
for zth in (1.0, 2.5, 4.0):
    for T in (5, 12, 25):
        for zeta in (0.3, 0.8):
            r = minimize(chi2, list(x0) + [zth, T, zeta], method='Nelder-Mead', options=dict(maxiter=1500, xatol=1e-5, fatol=1e-4))
            if best is None or r.fun < best.fun: best = r
best = minimize(chi2, best.x, method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-7, fatol=1e-6))
M = make(best.x); zz = M.zg; de = M.de / M.de[0]; d = float(best.fun - L)
out = dict(z_th=float(best.x[3]), T_gyr=float(best.x[4]), zeta=float(best.x[5]), delta_chi2=d, delta_AIC=d + 6, O1=bool(d + 6 <= -2),
           overshoots=bool(de[zz <= 3].max() > 1.0005), peak=float(de[zz <= 3].max()), z_peak=float(zz[zz <= 3][de[zz <= 3].argmax()]),
           rho_ratio={str(z): float(np.interp(z, zz, de)) for z in (0.5, 1, 2, 3)},
           ranking={'QCD': -3.89, 'particle_rate': -3.61, 'dec4': -2.92, 'overshoot_settle': d + 6, 'gravity_threshold': 0.70})
json.dump(out, open('overshoot.json', 'w'), indent=1); print(json.dumps(out, indent=1))
