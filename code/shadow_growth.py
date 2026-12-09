import json, numpy as np, cosmo, shadow
from scipy.integrate import solve_ivp
f=json.load(open('fits.json'))['bao+cmb+sn']
x=json.load(open('shadow.json'))['x']
S=shadow.Shadow(x); L=cosmo.Model('lcdm',f['lcdm']['x'])
print('shadow ok',S.ok,'chi2',S.chi2(),'Oc early %.4f today %.4f'%(S.Oce,S.Oc0))
def bg(M,a):
    if M.kind=='shadow':
        Y=M.s.sol(np.log(a)); u=Y[3]; rc=u/a**3; Ob=M.Ob_
        E=np.sqrt(M.Or/a**4+(Ob+u)/a**3+Y[1]); return E,rc,Ob/a**3
    Ob=(M.ob+0.000645)/M.h**2; return float(M.Ei(1/a-1)),(M.oc/M.h**2)/a**3,Ob/a**3
def grow(M):
    # per-particle coupling: dark matter density contrast not directly changed by the exchange
    def rhs(x,s):
        dc,db,y=s; a=np.exp(x); E,rc,rb=bg(M,a)
        return [-y/E,-y/E,(-2*E*y-1.5*(rc*dc+rb*db))/E]
    a0=1e-3; E0=bg(M,a0)[0]
    return solve_ivp(rhs,[np.log(a0),0],[a0,a0,-E0*a0],rtol=1e-9,atol=1e-14,dense_output=True)
res={}
for k,M in [('lcdm',L),('shadow',S)]:
    s=grow(M)
    def dm(a,M=M,s=s):
        E,rc,rb=bg(M,a); d=s.sol(np.log(a)); return (rc*d[0]+rb*d[1])/(rc+rb)
    Om0=bg(M,1.0)[1]+bg(M,1.0)[2]
    res[k]=dict(dm=dm,D0=dm(1.0),Om0=Om0)
s8L=0.811
for k,r in res.items():
    r['s8']=s8L*r['D0']/res['lcdm']['D0']; r['S8']=r['s8']*np.sqrt(r['Om0']/0.3)
    print('%-7s sigma8 %.4f  Omega_m today %.4f  S8 %.4f'%(k,r['s8'],r['Om0'],r['S8']))
print('f*sigma8:   z    LCDM   shadow   ratio')
out={}
for z in [0.3,0.5,0.7,1.0,1.5]:
    a=1/(1+z); hh=1e-4; v={}
    for k,r in res.items():
        fz=(np.log(r['dm'](a*np.exp(hh)))-np.log(r['dm'](a*np.exp(-hh))))/(2*hh)
        v[k]=r['s8']*r['dm'](a)/r['D0']*fz
    out[z]=v; print('        %.1f  %.4f  %.4f  %.4f'%(z,v['lcdm'],v['shadow'],v['shadow']/v['lcdm']))
json.dump(dict(s8={k:r['s8'] for k,r in res.items()},S8={k:r['S8'] for k,r in res.items()},Om0={k:r['Om0'] for k,r in res.items()},fs8={str(z):v for z,v in out.items()}),open('shadow_growth.json','w'),indent=1)
