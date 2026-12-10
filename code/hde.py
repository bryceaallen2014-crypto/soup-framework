"""v251 (see hde_predeclared.md): Li holographic dark energy fit."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C
def make(p):
    h,ob,oc,cc=p
    M=Model('lcdm',[h,ob,oc])
    if not (0.2<cc<5): M.ok=False; return M
    Om,Or=M.Om,M.Or; O0=1-Om-Or
    def rhs(x,y):
        O=y[0]; E2=(Om*np.exp(-3*x)+Or*np.exp(-4*x))/(1-O); Orx=Or*np.exp(-4*x)/E2
        return [O*((1-O)*(1+2*np.sqrt(max(O,0))/cc)+Orx)]
    z=M.zg; xs=np.log(1/(1+z))
    sol=solve_ivp(rhs,[0,xs.min()],[O0],t_eval=np.sort(xs)[::-1],rtol=1e-9,atol=1e-12)
    if not sol.success: M.ok=False; return M
    Ox=interp1d(sol.t,sol.y[0],kind='cubic',fill_value='extrapolate')(xs)
    E2=(Om*(1+z)**3+Or*(1+z)**4)/(1-Ox)
    M.de=Ox*E2; M.E=np.sqrt(E2); M.ODE=O0
    chi=cumulative_trapezoid(1/M.E,z,initial=0)*C/(100*h); M.chi=interp1d(z,chi,kind='cubic'); M.Ei=interp1d(z,M.E,kind='cubic')
    M.w0=-1/3-2*np.sqrt(O0)/(3*cc)
    return M
def chi2(p):
    try:
        M=make(p); return M.chi2(('bao','cmb','sn')) if M.ok else 1e10
    except Exception: return 1e10
base=json.load(open('zas_baselines.json')); L=base['lcdm']['chi2']; x0=base['lcdm']['x']
best=None
for c0 in (0.6,0.8,1.0,1.3):
    r=minimize(chi2,x0+[c0],method='Nelder-Mead',options={'xatol':1e-7,'fatol':1e-5,'maxiter':6000,'maxfev':8000})
    r=minimize(chi2,r.x,method='Nelder-Mead',options={'xatol':1e-8,'fatol':1e-6,'maxiter':6000,'maxfev':8000})
    if best is None or r.fun<best.fun: best=r
M=make(best.x)
# w(z) to check phantom crossing
z=M.zg; Om=M.Om; O=M.de/M.E**2; w=-1/3-2*np.sqrt(O)/(3*best.x[3])
cross=bool((w.min()<-1) and (w.max()>-1))
out=dict(best_x=list(map(float,best.x)),c=float(best.x[3]),chi2=float(best.fun),delta_chi2_vs_lcdm=float(best.fun-L),
         cpl_delta=float(base['cpl']['chi2']-L),w_today=float(M.w0),w_at_z1=float(np.interp(1,z,w)),crosses_minus1=cross,
         parts=dict(bao=float(M.chi2_bao()),cmb=float(M.chi2_cmb()),sn=float(M.chi2_sn())),
         lcdm_parts=dict(bao=base['lcdm']['bao'],cmb=base['lcdm']['cmb'],sn=base['lcdm']['sn']))
d=out['delta_chi2_vs_lcdm']; out['grade']='favoured' if d<=-3.84 else ('excluded' if d>=9 else 'inconclusive')
json.dump(out,open('hde.json','w'),indent=1); print(json.dumps(out,indent=1))
