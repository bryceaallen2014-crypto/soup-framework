import numpy as np, json
import mocks_run as R  # reuses lcdm rows and helper data (runs hub1 block again, quick)
from cosmo import bao, bao_icov, cmb_mean, cmb_icov, sn_mu, sn_icov
from scipy.linalg import cholesky
from scipy.stats import chi2 as C2
Tl = R.T[R.kind == 'lcdm']
Tp = np.load('theory_pipe.npy'); good = ~np.isnan(Tp).any(1); Tp = Tp[good]
T = np.vstack([Tl, Tp]); isl = np.r_[np.ones(len(Tl), bool), np.zeros(len(Tp), bool)]
nb, nc = 13, 3
Tb, Tc, Ts = T[:, :nb], T[:, nb:nb+nc], T[:, nb+nc:]
one = np.ones(len(sn_mu)); Cs1 = sn_icov @ one; s11 = one @ Cs1
CsT = Ts @ sn_icov; TCT = np.einsum('ij,ij->i', CsT, Ts); T1 = Ts @ Cs1
CbT = Tb @ bao_icov; CcT = Tc @ cmb_icov
def c2(db, dc, ds):
    rb = np.einsum('ij,jk,ik->i', db, bao_icov, db)[:, None] - 2*db@CbT.T + np.einsum('ij,ij->i', CbT, Tb)[None]
    rc = np.einsum('ij,jk,ik->i', dc, cmb_icov, dc)[:, None] - 2*dc@CcT.T + np.einsum('ij,ij->i', CcT, Tc)[None]
    A = np.einsum('ij,jk,ik->i', ds, sn_icov, ds)[:, None] - 2*ds@CsT.T + TCT[None]
    B = (ds@Cs1)[:, None] - T1[None]
    c = rb + rc + A - B**2/s11
    return c[:, ~isl].min(1) - c[:, isl].min(1), c
real, c = c2(bao.v.values[None], cmb_mean[None], sn_mu[None])
il = np.where(isl)[0][c[0, isl].argmin()]
print('real grid dchi2 pipeline', real)
rng = np.random.default_rng(2)
Lb = cholesky(np.linalg.inv(bao_icov), lower=True); Lc = cholesky(np.linalg.inv(cmb_icov), lower=True); Ls = cholesky(np.linalg.inv(sn_icov), lower=True)
out = []
for b in range(10):
    n = 100
    d, _ = c2(Tb[il] + rng.standard_normal((n, nb))@Lb.T, Tc[il] + rng.standard_normal((n, nc))@Lc.T, Ts[il] + rng.standard_normal((n, len(sn_mu)))@Ls.T)
    out += d.tolist()
out = np.array(out)
print('mocks median', np.median(out), 'frac <= real', np.mean(out <= real[0]), 'pct 1,5,16', np.percentile(out, [1, 5, 16]))
print('naive 2-dof p', C2.sf(-real[0], 2))
np.save('mock_dchi_pipe.npy', out)
