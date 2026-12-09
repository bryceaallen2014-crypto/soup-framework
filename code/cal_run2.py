import numpy as np, json
from cosmo import bao, bao_icov, cmb_mean, cmb_icov, sn_mu, sn_icov
from scipy.linalg import cholesky
from scipy.stats import chi2 as C2, norm
T=np.vstack([np.load('cal_theory.npy'),np.load('cal_theory_lcdm.npy')]).astype(float); keys=json.load(open('cal_keys.json'))+json.load(open('cal_keys_lcdm.json'))
good=~np.isnan(T).any(1); T=T[good]; keys=[k for k,g in zip(keys,good) if g]
kind=np.array([k[0] for k in keys]); kind[kind=='lcdm']='lcdm_coarse'; kind[kind=='lcdm_f']='lcdm'
nb,nc=13,3; Tb,Tc,Ts=T[:,:nb],T[:,nb:nb+nc],T[:,nb+nc:]
one=np.ones(len(sn_mu)); Cs1=sn_icov@one; s11=one@Cs1
CsT=Ts@sn_icov; TCT=np.einsum('ij,ij->i',CsT,Ts); T1=Ts@Cs1; CbT=Tb@bao_icov; CcT=Tc@cmb_icov
def c2(db,dc,ds):
    rb=np.einsum('ij,jk,ik->i',db,bao_icov,db)[:,None]-2*db@CbT.T+np.einsum('ij,ij->i',CbT,Tb)[None]
    rc=np.einsum('ij,jk,ik->i',dc,cmb_icov,dc)[:,None]-2*dc@CcT.T+np.einsum('ij,ij->i',CcT,Tc)[None]
    A=np.einsum('ij,jk,ik->i',ds,sn_icov,ds)[:,None]-2*ds@CsT.T+TCT[None]; B=(ds@Cs1)[:,None]-T1[None]
    c=rb+rc+A-B**2/s11; l=c[:,kind=='lcdm'].min(1)
    return {k:c[:,kind==k].min(1)-l for k in ['pipe','mem']}, c
real,c=c2(bao.v.values[None],cmb_mean[None],sn_mu[None])
il=np.where(kind=='lcdm')[0][c[0,kind=='lcdm'].argmin()]
print('real grid improvement: pipeline %.2f  membrane %.2f ; lcdm grid chi2 %.2f'%(real['pipe'][0],real['mem'][0],c[0,il]),flush=True)
rng=np.random.default_rng(11)
Lb=cholesky(np.linalg.inv(bao_icov),lower=True); Lc=cholesky(np.linalg.inv(cmb_icov),lower=True); Ls=cholesky(np.linalg.inv(sn_icov),lower=True)
out={'pipe':[],'mem':[]}
for b in range(20):
    n=50
    d,_=c2(Tb[il]+rng.standard_normal((n,nb))@Lb.T, Tc[il]+rng.standard_normal((n,nc))@Lc.T, Ts[il]+rng.standard_normal((n,len(sn_mu)))@Ls.T)
    for k in out: out[k]+=d[k].tolist()
res={}
for k in out:
    o=np.array(out[k]); p=np.mean(o<=real[k][0]); res[k]=dict(real=float(real[k][0]),p=float(p),pct=np.percentile(o,[1,5,16,50]).tolist())
    sig=norm.isf(p/2) if p>0 else float('inf')
    print('%s: real %.2f  mocks pct1/5/16/50 %s  share of noise doing as well %.3f  (~%.1f sigma two-sided)'%(k,real[k][0],np.round(res[k]['pct'],2),p,sig))
json.dump(res,open('cal_result.json','w'),indent=1)
