"""Growing lightest-neutrino mass: m1(z) = m0 * (y(z)/y0)^(1/4), y = free (untied) medium density.
Timing rule: tau = 1/H(z_nr), with 3.15 T_nu(z_nr) = m1(z_nr).  Iterate tau -> fit -> y(z) -> z_nr -> tau to a fixed point.
usage: python mavan.py <m0_meV> <tag> [var=y|de]"""
import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
import quick3
from scipy.optimize import minimize, brentq
TNU0 = 1.676e-4 * 1e3  # meV
m0 = float(sys.argv[1]); tag = sys.argv[2]; var = sys.argv[3] if len(sys.argv) > 3 else 'y'
def fit(t, x0):
    best = None
    for s in [x0, [x0[0], x0[1], x0[2] + 0.4], [x0[0], x0[1], x0[2] - 0.4]]:
        r = minimize(lambda p: quick3.chi('c', [p[0], p[1], p[2], t]), s, method='Nelder-Mead',
                     options={'xatol': 1e-5, 'fatol': 1e-4, 'maxiter': 400})
        if best is None or r.fun < best.fun: best = r
    return best
def timing(M, h, varying=True):
    z = M.zg; a = 1 / (1 + z); Y = M.s.sol(np.log(a))
    f = (np.clip(Y[1], 1e-30, None) / Y[1][0]) if var == 'y' else np.clip(M.de / M.de[0], 1e-30, None)
    m = lambda zz: m0 * (np.interp(zz, z, f) ** 0.25 if varying else 1.0)
    g = lambda zz: 3.15 * TNU0 * (1 + zz) - m(zz)
    znr = brentq(g, 0.0, 50.0)
    H = 100 * h * float(M.Ei(znr))                      # km/s/Mpc
    return znr, 977.79 / H, float(np.interp(2.0, z, f)) # Gyr
log = []; t = 2.81 if m0 < 2.4 else 2.39; x = [0.6864, 0.12272, 1.58]
for it in range(8):
    r = fit(t, x); x = r.x.tolist(); M = quick3.model('c', [x[0], x[1], x[2], t])
    zc, tc, _ = timing(M, x[0], False); zn, tn, f2 = timing(M, x[0], True)
    log.append(dict(it=it, tau_in=t, chi2=float(r.fun), k=float(np.exp(x[2])), x=x, z_nr_const=zc, tau_const=tc,
                    z_nr=zn, tau_out=tn, free_z2=f2, m1_at_znr=m0 * (f2 if False else 1) ))
    print(json.dumps(log[-1]), flush=True)
    open('mavan_%s.log' % tag, 'a').write(json.dumps(log[-1]) + '\n')
    if abs(tn - t) < 0.01: break
    t = 0.5 * t + 0.5 * tn if it > 2 else tn
json.dump(log, open('mavan_%s.json' % tag, 'w'), indent=1)
print('DONE')
