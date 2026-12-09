"""Shimmer: dark-energy sound speed c_s^2 < 1 lets the medium cluster. Quasi-static treatment in the growth equation:
delta_DE = (1+w) delta_m / (1 - 3w + (c_s k / aH)^2), w = -1 - dln rho_DE / 3 dln a (effective, from the model's DE history).
Poisson source becomes 1.5 (Om delta_m + ODE delta_DE). k = KEFF h/Mpc for the growth data. Scan log10 c_s^2 at fixed tau.
usage: python shimmer.py <tau_gyr> <tag>"""
import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
from scipy.integrate import solve_ivp
import calib2, quick3, joint as J
from scipy.optimize import minimize
CS2 = 1.0; KEFF = 0.1
def gshape_cs(kind, M, h, wb, wc):
    bg = J.bg_funcs('flag' if kind == 'shadow' else 'pipe', M, h, wb, wc); xs = np.linspace(np.log(1e-3), 0, 200)
    lz = np.log(1 + M.zg); lde = np.log(np.clip(M.de, 1e-30, None)); la = -lz
    o = np.argsort(la); dlnr = np.gradient(lde[o], la[o]); wtab = -1 - dlnr / 3; atab = np.exp(la[o])
    def rhs(x, s):
        d, y = s; a = np.exp(x); b = bg(a); E = b[0]
        w = np.interp(a, atab, wtab); rde = np.interp(a, atab, np.clip(M.de[o], 0, None)) / a**0 * (1 / 1)
        ode = rde / E**2 if False else rde  # rde is rho_DE / rho_crit0 (same units as b[1]+b[3])
        aH = a * E / 2997.92458
        dde = (1 + w) * d / (1 - 3 * w + CS2 * (KEFF / aH)**2)
        return [-y / E, (-2 * E * y - 1.5 * ((b[1] + b[3]) * d + ode * dde)) / E]
    a0 = 1e-3; s = solve_ivp(rhs, [xs[0], 0], [a0, -bg(a0)[0] * a0], t_eval=xs, rtol=1e-7, atol=1e-12)
    d = s.y[0]; E = np.array([bg(np.exp(x))[0] for x in xs]); f = (-s.y[1] / E) / d
    zz = 1 / np.exp(xs) - 1; D = d / a0 * 1e-3
    fs8 = np.interp(J.FS_Z, zz[::-1], (D * f)[::-1]); Om0 = bg(1.0)[1] + bg(1.0)[3]
    return np.concatenate([fs8, [D[-1] * np.sqrt(Om0 / 0.3)]])
calib2.gshape = gshape_cs
if __name__ == '__main__':
    tau = float(sys.argv[1]); tag = sys.argv[2]; x = [0.6864, 0.12272, 1.775]; out = []
    for lc in [0, -2, -3, -4, -5, -6, -7, -8]:
        CS2 = 10.0**lc; best = None
        for st in [x, [x[0], x[1], x[2] + 0.3], [x[0], x[1], x[2] - 0.3]]:
            r = minimize(lambda p: quick3.chi('c', [p[0], p[1], p[2], tau]), st, method='Nelder-Mead',
                         options={'xatol': 1e-5, 'fatol': 1e-4, 'maxiter': 400})
            if best is None or r.fun < best.fun: best = r
        x = best.x.tolist(); M = quick3.model('c', x + [tau]); g = gshape_cs('shadow', M, x[0], 0.0224, x[1])
        out.append(dict(log_cs2=lc, chi2=float(best.fun), x=x, k=float(np.exp(x[2])), fs8=g[:-1].tolist(), s8shape=float(g[-1])))
        print(json.dumps(out[-1]), flush=True); open('shimmer_%s.log' % tag, 'a').write(json.dumps(out[-1]) + '\n')
    json.dump(out, open('shimmer_%s.json' % tag, 'w'), indent=1); print('DONE')
