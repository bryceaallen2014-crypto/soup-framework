"""v275 (see qcdde_predeclared.md): QCD ghost dark energy rho = alpha H (+ beta H^2) vs DESI DR2 + Planck + Pantheon+."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C
def make(p, variant):
    if variant=='H': h,ob,oc=p; fb=0.0
    else: h,ob,oc,fb=p
    M=Model('lcdm',[h,ob,oc])
    if not (0<=fb<0.9): M.ok=False; return M
    Om,Or=M.Om,M.Or; z=M.zg; X=Om*(1+z)**3+Or*(1+z)**4
    Ode=1-Om-Or; Ob=fb*Ode; Og=Ode-Ob          # today: O_g (alpha H) + O_b (beta H^2)
    # E^2 = X + Og E + Ob E^2  ->  (1-Ob) E^2 - Og E - X = 0
    E=(Og+np.sqrt(Og**2+4*(1-Ob)*X))/(2*(1-Ob))
    M.E=E; M.de=Og*E+Ob*E**2; M.ODE=Ode
    chi=cumulative_trapezoid(1/E,z,initial=0)*C/(100*h); M.chi=interp1d(z,chi,kind='cubic'); M.Ei=interp1d(z,E,kind='cubic')
    return M
def chi2(p,v):
    try:
        M=make(p,v); return M.chi2(('bao','cmb','sn')) if M.ok else 1e10
    except Exception: return 1e10
base=json.load(open('zas_baselines.json')); L=base['lcdm']['chi2']; x0=base['lcdm']['x']
out={}
for v,starts in (('H',[x0]),('H+H2',[x0+[f] for f in (0.0,0.1,0.3,0.6)])):
    best=None
    for s in starts:
        r=minimize(chi2,s,args=(v,),method='Nelder-Mead',options={'xatol':1e-8,'fatol':1e-6,'maxiter':8000,'maxfev':10000})
        r=minimize(chi2,r.x,args=(v,),method='Nelder-Mead',options={'xatol':1e-9,'fatol':1e-7,'maxiter':8000,'maxfev':10000})
        if best is None or r.fun<best.fun: best=r
    M=make(best.x,v); z=M.zg
    # effective w from continuity: w = -1 - dln rho/(3 dln(1+z))
    lr=np.log(M.de); w=-1+np.gradient(lr,np.log(1+z))/3
    d=float(best.fun-L)
    out[v]=dict(x=list(map(float,best.x)),chi2=float(best.fun),delta_chi2=d,grade='favoured' if d<=-3.84 else ('excluded' if d>=9 else 'inconclusive'),
               parts=dict(bao=float(M.chi2_bao()),cmb=float(M.chi2_cmb()),sn=float(M.chi2_sn())),w0=float(w[0]),w_z1=float(np.interp(1,z,w)),
               DE_ratio_z1=float(np.interp(1,z,M.de)/M.ODE))
    print(v,json.dumps(out[v]))
# Z1
fpi,mpi,meta=0.092,0.135,0.958; h=out['H']['x'][0]; H0=2.1332e-42*h
rho_unit=fpi**2*mpi**2*H0/meta; rho_obs=8.098e-47*h**2*(1-make(out['H']['x'],'H').Om)
out['Z1']=dict(rho_obs_GeV4=rho_obs,rho_c1_GeV4=rho_unit,c_needed=rho_obs/rho_unit,grade='PASS' if 0.1<=rho_obs/rho_unit<=10 else 'FAIL')
out['lcdm_parts']=dict(bao=base['lcdm']['bao'],cmb=base['lcdm']['cmb'],sn=base['lcdm']['sn'])
print(out['Z1'],out['lcdm_parts'])
json.dump(out,open('qcdde.json','w'),indent=1)
