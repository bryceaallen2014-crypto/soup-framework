"""Step 2 calibrated noise test (grid proxy, as in the earlier shcal/cal scripts, now with growth).
Theory vector per grid point: DESI BAO (13) + Planck distance priors (3) + SN mu + growth shape g (fs8 x4, S8),
where growth = A * g and A (early amplitude) has a CMB prior. A is minimised analytically.
Mocks: LCDM best-fit grid point + Gaussian noise on every data block (incl. growth and the A prior)."""
import sys, json, numpy as np
sys.path.insert(0, '/home/claude/soup_src'); sys.path.insert(0, '/home/claude/work')
from multiprocessing import Pool
import cosmo, shadow
from mocks_prep import theory
from scipy.integrate import solve_ivp
import joint as J
OB = 0.0224
def gshape(kind, M, h, wb, wc):
    bg = J.bg_funcs('flag' if kind == 'shadow' else 'pipe', M, h, wb, wc); xs = np.linspace(np.log(1e-3), 0, 200)
    def rhs(x, s):
        d, y = s; a = np.exp(x); b = bg(a); E = b[0]; return [-y / E, (-2 * E * y - 1.5 * (b[1] + b[3]) * d) / E]
    a0 = 1e-3; s = solve_ivp(rhs, [xs[0], 0], [a0, -bg(a0)[0] * a0], t_eval=xs, rtol=1e-7, atol=1e-12)
    d = s.y[0]; E = np.array([bg(np.exp(x))[0] for x in xs]); f = (-s.y[1] / E) / d
    zz = 1 / np.exp(xs) - 1; D = d / a0 * 1e-3  # sigma8 per unit A: sigma8(z) = A * d(z)/a0 * 1e-3 ... scaled below
    fs8 = np.interp(J.FS_Z, zz[::-1], (D * f)[::-1])
    Om0 = bg(1.0)[1] + bg(1.0)[3]
    return np.concatenate([fs8, [D[-1] * np.sqrt(Om0 / 0.3)]])
def job(a):
    kind, p1, p2, p3, h, oc = a
    try:
        if kind == 'lcdm': M = cosmo.Model('lcdm', [h, OB, oc])
        elif kind == 'pipe': M = cosmo.Model('pipe', [h, OB, oc, p1, p2])
        else: M = shadow.Shadow([h, OB, oc, p1, p2, p3])
        if not M.ok: return (list(a), None)
        return (list(a), np.concatenate([theory(M), gshape(kind, M, h, OB, oc)]).tolist())
    except Exception:
        return (list(a), None)
if __name__ == '__main__':
    hs = np.round(np.arange(0.664, 0.7001, 0.004), 4); ocs = [0.1195, 0.1205, 0.1215, 0.1225, 0.1235]
    hf = np.round(np.arange(0.664, 0.7001, 0.001), 4); ocf = np.round(np.arange(0.1190, 0.12401, 0.0005), 5)
    jobs = [('lcdm', 0, 0, 0, h, oc) for h in hf for oc in ocf]
    jobs += [('pipe', t, z, 0, h, oc) for t in [1.0, 1.5, 2.0, 2.5, 3.0, 4.0] for z in [0.3, 0.45, 0.6, 0.75, 0.9, 1.2] for h in hs for oc in ocs]
    jobs += [('shadow', k, m, t, h, oc) for k in [3, 5, 7, 10, 14, 20] for m in [0.5, 0.8, 1.0, 1.25, 1.5, 2.0] for t in [2, 3, 4, 5.5, 7] for h in hs for oc in ocs]
    print(len(jobs), flush=True)
    with Pool(2) as p: res = p.map(job, jobs, chunksize=20)
    L = 13 + 3 + len(cosmo.sn_z) + 5
    np.save('cal2_theory.npy', np.array([r[1] if r[1] else [np.nan] * L for r in res], dtype=np.float64))
    json.dump([r[0] for r in res], open('cal2_keys.json', 'w'))
    print(len(res), sum(r[1] is None for r in res), flush=True)
