"""Forecast: replace DESI BAO values with the soup model's predictions (mock), shrink the BAO covariance by s^2,
and ask how strongly a model-free fit separates rho_DE(z=2) = 45% from 100% (profile delta chi^2)."""
import json, numpy as np, warnings; warnings.filterwarnings('ignore')
import recon, quick3, cosmo
L = json.load(open('/home/claude/work/mavan_A.json'))[-1]; p = L['x'] + [L['tau_out']]; M = quick3.model('c', p)
rd = M.rd(); th = []
for z, q in zip(cosmo.bao.z, cosmo.bao.q):
    DM = M.chi(z); DH = cosmo.C / (100 * M.h * M.Ei(z))
    th.append({'DM_over_rs': DM, 'DH_over_rs': DH, 'DV_over_rs': (z * DM**2 * DH)**(1 / 3)}[q] / rd)
cosmo.bao['v'] = np.array(th); ic0 = cosmo.bao_icov.copy(); out = []
for s in [1.0, 0.6, 0.4, 0.3, 0.2]:
    cosmo.bao_icov = ic0 / s**2
    a = recon.fit(0.45); b = recon.fit(1.0)
    out.append(dict(bao_error_scale=s, chi2_045=float(a.fun), chi2_100=float(b.fun), dchi2=float(b.fun - a.fun)))
    print(json.dumps(out[-1]), flush=True)
json.dump(out, open('/home/claude/work/forecast.json', 'w'), indent=1); print('DONE')
