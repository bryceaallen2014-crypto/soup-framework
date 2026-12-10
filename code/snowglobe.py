"""v248 (see snowglobe_predeclared.md): LambdaCDM + Omega_k on DESI DR2 BAO + compressed Planck + Pantheon+."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C
def make(p):
    h,ob,oc,ok=p
    M=Model('lcdm',[h,ob,oc])
    if abs(ok)>0.2: M.ok=False; return M
    z=M.zg; M.ODE=1-M.Om-M.Or-ok; M.de=M.ODE*np.ones_like(z)
    M.E=np.sqrt(M.Or*(1+z)**4+M.Om*(1+z)**3+ok*(1+z)**2+M.de)
    chi=cumulative_trapezoid(1/M.E,z,initial=0)*C/(100*h); DH0=C/(100*h)
    if abs(ok)<1e-9: DM=chi
    elif ok>0: DM=DH0/np.sqrt(ok)*np.sinh(np.sqrt(ok)*chi/DH0)
    else: DM=DH0/np.sqrt(-ok)*np.sin(np.sqrt(-ok)*chi/DH0)
    M.chi=interp1d(z,DM,kind='cubic'); M.Ei=interp1d(z,M.E,kind='cubic')
    return M
def chi2(p):
    try:
        M=make(p); return M.chi2(('bao','cmb','sn')) if M.ok else 1e10
    except Exception: return 1e10
x0=json.load(open('zas_baselines.json'))['lcdm']['x']
best=None
for ok0 in (0.0,0.003,-0.003):
    r=minimize(chi2,x0+[ok0],method='Nelder-Mead',options={'xatol':1e-7,'fatol':1e-5,'maxiter':6000,'maxfev':8000})
    r=minimize(chi2,r.x,method='Nelder-Mead',options={'xatol':1e-8,'fatol':1e-6,'maxiter':6000,'maxfev':8000})
    if best is None or r.fun<best.fun: best=r
def prof(ok):
    f=lambda q: chi2([q[0],q[1],q[2],ok])
    r=minimize(f,best.x[:3],method='Nelder-Mead',options={'xatol':1e-8,'fatol':1e-6,'maxiter':6000,'maxfev':8000})
    return r.fun
grid=np.round(np.linspace(-0.006,0.012,37),5); P={float(o):prof(o)-best.fun for o in grid}
okb=float(best.x[3])
# 1-sigma from profile: delta chi2 = 1 crossings
oks=np.array(list(P.keys())); d=np.array(list(P.values()))
lo=np.interp(1.0,d[oks<okb][::-1],oks[oks<okb][::-1]); hi=np.interp(1.0,d[oks>okb],oks[oks>okb])
d_m1e4=prof(-1e-4)-best.fun; d0=prof(0.0)-best.fun
out=dict(best=dict(x=list(map(float,best.x)),chi2=float(best.fun),Omega_k=okb,sigma_lo=float(okb-lo),sigma_hi=float(hi-okb)),
         dchi2_at_minus_1e4=float(d_m1e4),dchi2_at_0=float(d0),significance_open=float(np.sqrt(max(d0,0))),profile=P)
sig=(okb-0.0021)/np.hypot(0.5*(hi-lo),0.0011)
out['G3_pull_vs_DESI']=float(sig)
out['grades']=dict(G1=bool(d_m1e4<9),G3=bool(abs(sig)<2))
json.dump(out,open('snowglobe.json','w'),indent=1); print(json.dumps({k:v for k,v in out.items() if k!='profile'},indent=1))
