import numpy as np, json
from cosmo import bao, bao_icov, cmb_mean, cmb_icov, sn_mu, sn_icov
from scipy.linalg import cholesky
from scipy.stats import chi2 as C2
T=np.load('mem_theory.npy'); keys=json.load(open('mem_keys.json'))
good=~np.isnan(T).any(1); T=T[good]; keys=[k for k,g in zip(keys,good) if g]
kind=np.array([k[0] for k in keys])
nb,nc=13,3; Tb,Tc,Ts=T[:,:nb],T[:,nb:nb+nc],T[:,nb+nc:]
one=np.ones(len(sn_mu)); Cs1=sn_icov@one; s11=one@Cs1
CsT=Ts@sn_icov; TCT=np.einsum('ij,ij->i',CsT,Ts); T1=Ts@Cs1; CbT=Tb@bao_icov; CcT=Tc@cmb_icov
def c2(db,dc,ds):
    rb=np.einsum('ij,jk,ik->i',db,bao_icov,db)[:,None]-2*db@CbT.T+np.einsum('ij,ij->i',CbT,Tb)[None]
    rc=np.einsum('ij,jk,ik->i',dc,cmb_icov,dc)[:,None]-2*dc@CcT.T+np.einsum('ij,ij->i',CcT,Tc)[None]
    A=np.einsum('ij,jk,ik->i',ds,sn_icov,ds)[:,None]-2*ds@CsT.T+TCT[None]; B=(ds@Cs1)[:,None]-T1[None]
    c=rb+rc+A-B**2/s11
    return c[:,kind=='mem'].min(1)-c[:,kind=='lcdm'].min(1), c
real,c=c2(bao.v.values[None],cmb_mean[None],sn_mu[None])
il=np.where(kind=='lcdm')[0][c[0,kind=='lcdm'].argmin()]
im=np.where(kind=='mem')[0][c[0,kind=='mem'].argmin()]
print('real grid dchi2 membrane',real,'best grid point',keys[im])
rng=np.random.default_rng(7)
Lb=cholesky(np.linalg.inv(bao_icov),lower=True); Lc=cholesky(np.linalg.inv(cmb_icov),lower=True); Ls=cholesky(np.linalg.inv(sn_icov),lower=True)
out=[]
for b in range(10):
    n=100
    d,_=c2(Tb[il]+rng.standard_normal((n,nb))@Lb.T, Tc[il]+rng.standard_normal((n,nc))@Lc.T, Ts[il]+rng.standard_normal((n,len(sn_mu)))@Ls.T)
    out+=d.tolist()
out=np.array(out); np.save('mock_dchi_mem.npy',out)
pipe=np.load('mock_dchi_pipe.npy')
print('membrane mocks: median %.2f  pct1/5/16 %s  frac<=real %.4f'%(np.median(out),np.round(np.percentile(out,[1,5,16]),2),np.mean(out<=real[0])))
print('pipeline mocks for comparison: median %.2f pct1/5/16 %s'%(np.median(pipe),np.round(np.percentile(pipe,[1,5,16]),2)))
print('naive 3-dof p %.4f'%C2.sf(-real[0],3))
