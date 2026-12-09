"""Fast screening of drive rules: compressed CMB + DESI BAO + Pantheon+ + growth (fs8 + DES Y6 S8, sigma8 amplitude
with the CMB-based prior used in calib2). Fits h, wc, log k, tau (wb fixed 0.0224)."""
import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
import drivers, shadow, cosmo, calib2, joint as J
from scipy.optimize import minimize
Mp = cosmo.Model('lcdm', [0.6736, 0.02237, 0.1200]); gP = calib2.gshape('lcdm', Mp, 0.6736, 0.02237, 0.1200)
A0 = 0.8111 / (gP[4] / np.sqrt(Mp.Om / 0.3)); SA = A0 * 0.0074
Ig = np.zeros((5, 5)); Ig[:4, :4] = J.FS_IC; Ig[4, 4] = 1 / J.S8_SIG**2; dg = np.concatenate([J.FS_V, [J.S8_DES]])
def growth_chi2(kind, M, h, wc):
    g = calib2.gshape('shadow' if kind != 'lcdm' else 'lcdm', M, h, 0.0224, wc)
    P = g @ Ig @ g + 1 / SA**2; q = g @ Ig @ dg + A0 / SA**2; r = dg @ Ig @ dg + A0**2 / SA**2
    return r - q**2 / P
def model(kind, p):
    h, wc = p[:2]
    if kind == 'lcdm': return cosmo.Model('lcdm', [h, 0.0224, wc])
    if kind == 'flag': return shadow.Shadow([h, 0.0224, wc, np.exp(p[2]), p[3], p[4]])
    return drivers.Drv(kind, [h, 0.0224, wc, np.exp(p[2]), p[3]])
def chi(kind, p):
    try:
        M = model(kind, p)
        if not M.ok: return 1e9
        return M.chi2() + growth_chi2(kind, M, p[0], p[1])
    except Exception: return 1e9
if __name__ == '__main__':
    kind = sys.argv[1]; best = None
    nst = [[0.68, 0.1195, np.log(k), t] for k, t in [(5, 3.5), (2, 1.5), (20, 6)]]
    starts = {'lcdm': [[0.68, 0.1195]], 'flag': [[0.68, 0.1195, np.log(7.5), 1.05, 3.9], [0.68, 0.1195, np.log(12), 1.27, 5.7]],
              'h': [[0.68, 0.1195, np.log(k), t] for k in [0.3, 3, 30] for t in [1, 3, 8]],
              'c': [[0.68, 0.1195, np.log(k), t] for k in [1, 10, 50] for t in [2, 5, 9]],
              'hc': [[0.68, 0.1195, np.log(k), t] for k in [1, 10, 100] for t in [2, 5, 9]],
              'e': [[0.68, 0.1195, np.log(k), t] for k in [0.3, 1, 3, 10] for t in [0.5, 1.5, 3, 6]],
              'b1': [[0.68, 0.1195, np.log(k), t] for k in [0.3, 3, 30] for t in [1, 3, 8]],
              'b': [[0.68, 0.1195, np.log(k), t] for k in [0.3, 3, 30] for t in [1, 3, 8]]}.get(kind, nst)
    for s in starts:
        r = minimize(lambda p: chi(kind, p), s, method='Nelder-Mead', options={'xatol': 1e-4, 'fatol': 1e-3, 'maxiter': 600})
        if best is None or r.fun < best.fun: best = r
    M = model(kind, best.x); out = dict(kind=kind, chi2=float(best.fun), x=best.x.tolist())
    if kind != 'lcdm':
        zz = np.linspace(0, 3, 301); de = np.interp(zz, M.zg, M.de) / M.de[0]; i = int(de.argmax())
        out.update(peak=float(de[i]), zpeak=float(zz[i]), de_z2=float(np.interp(2, zz, de)), dm=float(100 * (M.Oc0 / M.Oce - 1)))
        # switch-on time: when y first reaches 10% / 50% of its final level
        xs = np.linspace(np.log(1e-3), 0, 2000); Y = M.s.sol(xs); y = Y[1] / Y[1][-1]; t = Y[0] * 9.7779 / best.x[0]
        for f in (0.1, 0.5):
            j = int(np.argmax(y >= f)); out[f'z{int(f*100)}'] = float(1 / np.exp(xs[j]) - 1); out[f't{int(f*100)}_gyr'] = float(t[j])
    json.dump(out, open(f'q3_{kind}.json', 'w'), indent=1); print(json.dumps(out), flush=True)
