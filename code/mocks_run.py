import numpy as np, json
from cosmo import bao, bao_icov, cmb_mean, cmb_icov, sn_mu, sn_icov
from scipy.linalg import cholesky
T = np.load('theory.npy'); keys = json.load(open('theory_keys.json'))
good = ~np.isnan(T).any(1); T = T[good]; keys = [k for k, g in zip(keys, good) if g]
kind = np.array([k[0] for k in keys]); ms = np.array([k[1] for k in keys])
nb, nc = 13, 3
Tb, Tc, Ts = T[:, :nb], T[:, nb:nb+nc], T[:, nb+nc:]
one = np.ones(len(sn_mu)); Cs1 = sn_icov @ one; s11 = one @ Cs1
CsT = Ts @ sn_icov  # rows: C T
TCT = np.einsum('ij,ij->i', CsT, Ts); T1 = Ts @ Cs1
CbT = Tb @ bao_icov; CcT = Tc @ cmb_icov
def chi2_all(db, dc, ds):
    # returns chi2 for each theory row, for a batch of mocks: arrays (nmock, ntheory)
    rb = (db @ bao_icov @ db.T).diagonal()[:, None] - 2 * db @ CbT.T + np.einsum('ij,ij->i', CbT, Tb)[None]
    rc = (dc @ cmb_icov @ dc.T).diagonal()[:, None] - 2 * dc @ CcT.T + np.einsum('ij,ij->i', CcT, Tc)[None]
    dCd = np.einsum('ij,jk,ik->i', ds, sn_icov, ds)[:, None]
    A = dCd - 2 * ds @ CsT.T + TCT[None]
    B = (ds @ Cs1)[:, None] - T1[None]
    return rb + rc + A - B**2 / s11
def dchi(db, dc, ds):
    c = chi2_all(db, dc, ds)
    l = c[:, kind == 'lcdm'].min(1); hb = c[:, kind == 'hub1']
    return hb.min(1) - l, ms[kind == 'hub1'][hb.argmin(1)], c
# real data
real, mreal, c = dchi(bao.v.values[None], cmb_mean[None], sn_mu[None])
il = np.where(kind == 'lcdm')[0][c[0, kind == 'lcdm'].argmin()]
print('real-data grid dchi2', real, 'best m', mreal, 'lcdm chi2', c[0, il])
# mocks from best-fit lcdm row
rng = np.random.default_rng(1)
Lb = cholesky(np.linalg.inv(bao_icov), lower=True); Lc = cholesky(np.linalg.inv(cmb_icov), lower=True)
Ls = cholesky(np.linalg.inv(sn_icov), lower=True)
out = []; mm = []
for b in range(10):
    n = 100
    db = Tb[il] + rng.standard_normal((n, nb)) @ Lb.T
    dc = Tc[il] + rng.standard_normal((n, nc)) @ Lc.T
    ds = Ts[il] + rng.standard_normal((n, len(sn_mu))) @ Ls.T
    d, m, _ = dchi(db, dc, ds); out += d.tolist(); mm += m.tolist()
out = np.array(out)
print('mocks', len(out), 'median dchi2', np.median(out), 'frac <= real', np.mean(out <= real[0]))
print('percentiles 5,16,50', np.percentile(out, [5, 16, 50]))
print('naive 1-dof p for real', __import__('scipy.stats', fromlist=['chi2']).chi2.sf(-real[0], 1))
np.save('mock_dchi.npy', out)
