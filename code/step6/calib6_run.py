import sys, json, numpy as np
sys.path.insert(0, '/home/claude/soup_src'); sys.path.insert(0, '/home/claude/work')
from cosmo import bao, bao_icov, cmb_mean, cmb_icov, sn_mu, sn_icov
import cosmo, joint as J, calib2
from scipy.linalg import cholesky
from scipy.stats import norm
NMOCK = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
T = np.load('cal3_theory.npy'); keys = json.load(open('cal3_keys.json'))
good = ~np.isnan(T).any(1); T = T[good]; keys = [k for k, g in zip(keys, good) if g]
kind = np.array([k[0] for k in keys]); ns = len(sn_mu)
Tb, Tc, Ts, G = T[:, :13], T[:, 13:16], T[:, 16:16 + ns], T[:, 16 + ns:]
Ig = np.zeros((5, 5)); Ig[:4, :4] = J.FS_IC; Ig[4, 4] = 1 / J.S8_SIG**2
# CMB amplitude prior: Planck 2018 LCDM sigma8 = 0.8111 +/- 0.0060 at its best fit -> A = sigma8 / d(0)
Mp = cosmo.Model('lcdm', [0.6736, 0.02237, 0.1200]); gP = calib2.gshape('lcdm', Mp, 0.6736, 0.02237, 0.1200)
A_obs_real = 0.8111 / (gP[4] / np.sqrt((Mp.Om) / 0.3)); SIGA = A_obs_real * 0.0074
one = np.ones(ns); Cs1 = sn_icov @ one; s11 = one @ Cs1
CsT = Ts @ sn_icov; TCT = np.einsum('ij,ij->i', CsT, Ts); T1 = Ts @ Cs1; CbT = Tb @ bao_icov; CcT = Tc @ cmb_icov
GI = G @ Ig; P = np.einsum('ij,ij->i', GI, G) + 1 / SIGA**2
def c2(db, dc, ds, dg, aobs):
    rb = np.einsum('ij,jk,ik->i', db, bao_icov, db)[:, None] - 2 * db @ CbT.T + np.einsum('ij,ij->i', CbT, Tb)[None]
    rc = np.einsum('ij,jk,ik->i', dc, cmb_icov, dc)[:, None] - 2 * dc @ CcT.T + np.einsum('ij,ij->i', CcT, Tc)[None]
    A = np.einsum('ij,jk,ik->i', ds, sn_icov, ds)[:, None] - 2 * ds @ CsT.T + TCT[None]; B = (ds @ Cs1)[:, None] - T1[None]
    r = np.einsum('ij,jk,ik->i', dg, Ig, dg) + aobs**2 / SIGA**2
    q = dg @ GI.T + (aobs / SIGA**2)[:, None]
    cg = r[:, None] - q**2 / P[None]
    c = rb + rc + A - B**2 / s11 + cg; l = c[:, kind == 'lcdm'].min(1)
    d = {k: c[:, kind == k].min(1) - l for k in ['pipe', 'shadow', 'drvc']}
    d['any'] = np.minimum(np.minimum(d['pipe'], d['shadow']), d['drvc'])
    return d, c, q / P[None]
dreal = np.concatenate([J.FS_V, [J.S8_DES]])[None]
real, c, Ab = c2(bao.v.values[None], cmb_mean[None], sn_mu[None], dreal, np.array([A_obs_real]))
il = np.where(kind == 'lcdm')[0][c[0, kind == 'lcdm'].argmin()]; Atrue = Ab[0, il]
for k in ['pipe', 'shadow', 'drvc']:
    ib = np.where(kind == k)[0][c[0, kind == k].argmin()]; print(k, 'best grid point', keys[ib], 'dchi2 %.2f' % real[k][0])
print('lcdm null point', keys[il], 'chi2 %.2f A %.4f' % (c[0, il], Atrue), flush=True)
rng = np.random.default_rng(23)
Lb = cholesky(np.linalg.inv(bao_icov), lower=True); Lc = cholesky(np.linalg.inv(cmb_icov), lower=True)
Ls = cholesky(np.linalg.inv(sn_icov), lower=True); Lg = cholesky(np.linalg.inv(Ig), lower=True)
out = {'pipe': [], 'shadow': [], 'drvc': [], 'any': []}
for b in range(NMOCK // 50):
    n = 50
    d, _, _ = c2(Tb[il] + rng.standard_normal((n, 13)) @ Lb.T, Tc[il] + rng.standard_normal((n, 3)) @ Lc.T,
                 Ts[il] + rng.standard_normal((n, ns)) @ Ls.T, Atrue * G[il] + rng.standard_normal((n, 5)) @ Lg.T,
                 Atrue + SIGA * rng.standard_normal(n))
    for k in out: out[k] += d[k].tolist()
res = {}
for k in out:
    o = np.array(out[k]); p = float(np.mean(o <= real[k][0])); res[k] = dict(real=float(real[k][0]), p=p, n=len(o), pct=np.percentile(o, [1, 5, 16, 50]).tolist())
    print('%s: real %.2f  mocks pct1/5/16/50 %s  p %.4f  (~%.2f sigma)' % (k, real[k][0], np.round(res[k]['pct'], 2), p, norm.isf(p / 2) if p > 0 else np.inf), flush=True)
json.dump(res, open('cal6_result.json', 'w'), indent=1)
