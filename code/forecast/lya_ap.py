"""Swap DESI DR2 Lya BAO (z=2.33) for the joint Lya AP+BAO result (arXiv:2607.27410): DH/rd = 8.600 +- 0.066,
DM/rd = 39.32 +- 0.33. Correlation not given in the abstract: assumed equal to DR2 Lya BAO (-0.43); also run with 0.
Refit constant DE, the soup model (tau = 3.657 Gyr), and profile the model-free z = 2 node."""
import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
import drivers, cosmo, quick3, recon
from scipy.optimize import minimize
rho = float(sys.argv[1]) if len(sys.argv) > 1 else -0.4306
C = np.linalg.inv(cosmo.bao_icov); s = np.array([0.066, 0.33])
C[11, :] = 0; C[:, 11] = 0; C[12, :] = 0; C[:, 12] = 0
C[11, 11], C[12, 12] = s[0]**2, s[1]**2; C[11, 12] = C[12, 11] = rho * s[0] * s[1]
cosmo.bao.loc[11, 'v'] = 8.600; cosmo.bao.loc[12, 'v'] = 39.32; cosmo.bao_icov = np.linalg.inv(C)
out = dict(rho=rho)
l = minimize(lambda p: quick3.chi('lcdm', p), [0.68, 0.12], method='Nelder-Mead'); out['constant'] = float(l.fun)
L = json.load(open('mavan_A.json'))[-1]; x = L['x']; tau = L['tau_out']
best = None
for st in [x, [x[0], x[1], x[2] + 0.3], [x[0], x[1], x[2] - 0.3]]:
    r = minimize(lambda p: quick3.chi('c', [p[0], p[1], p[2], tau]), st, method='Nelder-Mead', options={'xatol': 1e-5, 'fatol': 1e-4, 'maxiter': 400})
    if best is None or r.fun < best.fun: best = r
out['soup'] = float(best.fun); out['soup_k'] = float(np.exp(best.x[2])); out['dchi2'] = out['soup'] - out['constant']
M = quick3.model('c', [*best.x, tau]); rd = M.rd()
out['soup_pred'] = dict(DH=float(cosmo.C / (100 * M.h * M.Ei(2.33)) / rd), DM=float(M.chi(2.33) / rd))
ML = quick3.model('lcdm', list(l.x)); rdl = ML.rd()
out['const_pred'] = dict(DH=float(cosmo.C / (100 * ML.h * ML.Ei(2.33)) / rdl), DM=float(ML.chi(2.33) / rdl))
print(json.dumps(out), flush=True)
a = recon.fit(0.45); b = recon.fit(1.0); fr = recon.fit()
out['recon'] = dict(chi2_free=float(fr.fun), chi2_045=float(a.fun), chi2_100=float(b.fun), dchi2_100_vs_045=float(b.fun - a.fun), free_nodes=fr.x[2:].tolist())
print(json.dumps(out), flush=True); json.dump(out, open('lya_ap_%s.json' % ('rho0' if rho == 0 else 'rhoDR2'), 'w'), indent=1); print('DONE')
