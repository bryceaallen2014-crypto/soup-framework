"""Derived prediction ranges from the clumping-rule chain, plus full-likelihood importance reweighting of a thinned subset.
Reweighting: w = L_full / L_proxy with the CMB-only parameters (wb, ns, logA, tau_reio, A_planck) held at the full best fit."""
import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
import quick3, drivers, calib2, joint as J, step3
from scipy.integrate import quad
from multiprocessing import Pool
ch = np.load('chain.npy'); lp = np.load('chainlp.npy'); burn = 250
S = ch[burn:].reshape(-1, 4); L = lp[burn:].reshape(-1); ok = np.isfinite(L); S, L = S[ok], L[ok]
rng = np.random.default_rng(1); idx = rng.choice(len(S), size=min(int(sys.argv[1]), len(S)), replace=False)
d21, d31 = 7.49e-5, 2.513e-3; I = quad(lambda x: x**2 * np.sqrt(1 + x**2), 0, 1)[0]
def derived(p):
    h, wc, lk, t = p
    try:
        M = drivers.Drv('c', [h, 0.0224, wc, np.exp(lk), t])
        if not M.ok: return None
        zz = np.linspace(0, 3, 301); de = np.interp(zz, M.zg, M.de) / M.de[0]; i = int(de.argmax())
        xs = np.linspace(np.log(1e-3), 0, 1500); Y = M.s.sol(xs); y = Y[1] / Y[1][-1]; z10 = float(1 / np.exp(xs[int(np.argmax(y >= 0.1))]) - 1)
        g = calib2.gshape('shadow', M, h, 0.0224, wc); Ig = quick3.Ig; dg = quick3.dg
        P = g @ Ig @ g + 1 / quick3.SA**2; q = g @ Ig @ dg + quick3.A0 / quick3.SA**2; S8 = (q / P) * g[4]
        rho = M.yout * 8.0992e-11 * h**2; out = dict(de_z2=float(np.interp(2, zz, de)), peak=float(de[i]), zpeak=float(zz[i]),
            dm=float(100 * (M.Oc0 / M.Oce - 1)), z10=z10, S8=float(S8), floor_meV=float(1e3 * rho**0.25), tau=float(t), k=float(np.exp(lk)), h=float(h))
        for name, m1 in [('sum_m4', rho**0.25), ('sum_phase', (rho * 2 * np.pi**2 / (2 * I))**0.25), ('sum_cw', (rho * 128 * np.pi**2 / 6)**0.25)]:
            out[name] = float(1e3 * (m1 + np.sqrt(m1**2 + d21) + np.sqrt(m1**2 + d31)))
        return out
    except Exception: return None
xb = json.load(open('det3_drv_c.json'))['x']
def full(p):
    h, wc, lk, t = p
    x = [h, xb[1], wc, xb[3], xb[4], xb[5], xb[6], float(np.exp(lk)), float(t)]
    J.set_catalogue('pantheon+'); c, _ = J.evaluate('drv_c', x); return c
if __name__ == '__main__':
    with Pool(2) as pool: D = pool.map(derived, [S[i] for i in idx])
    keep = [j for j, d in enumerate(D) if d]; D = [D[j] for j in keep]; idk = idx[keep]
    json.dump(dict(samples=D), open('post_derived.json', 'w'))
    nf = int(sys.argv[2]); sub = idk[:nf]
    with Pool(2) as pool: CF = pool.map(full, [S[i] for i in sub])
    CF = np.array(CF); lw = -0.5 * CF - L[sub]; lw -= lw[np.isfinite(lw)].max(); w = np.where(np.isfinite(lw), np.exp(lw), 0); w /= w.sum()
    ess = 1 / np.sum(w**2)
    def summ(key, weights=None, rows=D):
        v = np.array([r[key] for r in rows]); ww = np.ones(len(v)) / len(v) if weights is None else weights
        o = np.argsort(v); c = np.cumsum(ww[o]); q = lambda p: float(v[o][np.searchsorted(c, p)])
        return (q(0.5), q(0.16), q(0.84), q(0.025), q(0.975))
    keys = ['de_z2', 'peak', 'zpeak', 'dm', 'z10', 'S8', 'floor_meV', 'sum_m4', 'sum_phase', 'sum_cw', 'tau', 'k', 'h']
    res = {'proxy': {k: summ(k) for k in keys}, 'full_reweighted': {k: summ(k, w, D[:nf]) for k in keys}, 'ess': float(ess), 'n_proxy': len(D), 'n_full': nf}
    json.dump(res, open('post_result.json', 'w'), indent=1)
    for k in keys: print('%-10s proxy %s   reweighted %s' % (k, np.round(res['proxy'][k][:3], 3), np.round(res['full_reweighted'][k][:3], 3)))
    print('ESS', round(ess, 1), 'of', nf)
