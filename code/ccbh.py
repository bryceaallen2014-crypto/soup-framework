"""v253 (see ccbh_predeclared.md)."""
import numpy as np, json
from scipy.optimize import minimize, minimize_scalar
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C
psi=lambda z: 0.015*(1+z)**2.7/(1+((1+z)/2.9)**5.6)
def shape(z,Om,k):
    zz=np.concatenate([np.linspace(0,3,600),np.geomspace(3.01,1200,600)])
    H=np.sqrt(Om*(1+zz)**3+(1-Om))
    integrand=psi(zz)*(1+zz)**k/((1+zz)*H)          # psi a_f^-k dt_f
    # cumulative from high z down to z: I(z) = Int_z^inf
    rev=cumulative_trapezoid(integrand[::-1],zz[::-1],initial=0)[::-1]*(-1)
    I=rev-rev[-1]  # Int_z^zmax
    I=I/I[0]
    f=(1+zz)**(-(k-3))*I                             # a^(k-3) * I
    return np.interp(z,zz,f/f[0])
def make(p,k):
    h,ob,oc=p[:3]
    M=Model('lcdm',[h,ob,oc])
    z=M.zg; M.de=M.ODE*shape(z,M.Om,k)
    M.E=np.sqrt(M.Or*(1+z)**4+M.Om*(1+z)**3+M.de)
    chi=cumulative_trapezoid(1/M.E,z,initial=0)*C/(100*h); M.chi=interp1d(z,chi,kind='cubic'); M.Ei=interp1d(z,M.E,kind='cubic')
    return M
def chi2(p,k):
    try:
        M=make(p,k); return M.chi2(('bao','cmb','sn'))
    except Exception: return 1e10
def fitk(k,x0):
    r=minimize(lambda q: chi2(q,k),x0,method='Nelder-Mead',options={'xatol':1e-7,'fatol':1e-5,'maxiter':5000})
    r=minimize(lambda q: chi2(q,k),r.x,method='Nelder-Mead',options={'xatol':1e-8,'fatol':1e-6,'maxiter':5000})
    return r
base=json.load(open('zas_baselines.json')); L=base['lcdm']['chi2']; x0=base['lcdm']['x']
r3=fitk(3.0,x0); M=make(r3.x,3.0)
zs=np.array([0,0.5,1,2,3]); de=np.interp(zs,M.zg,M.de)/M.de[0]
prof={}
for k in np.arange(0,6.01,0.5):
    r=fitk(float(k),x0); prof[float(k)]=float(r.fun-L); print('k',k,round(r.fun-L,2),flush=True)
kb=min(prof,key=prof.get)
out=dict(V1=dict(x=list(map(float,r3.x)),delta_chi2=float(r3.fun-L),de_ratio_at_z={str(z):float(v) for z,v in zip(zs,de)},
         parts=dict(bao=float(M.chi2_bao()),cmb=float(M.chi2_cmb()),sn=float(M.chi2_sn()))),
         V2_profile=prof,V2_best_k=kb,V2_best_delta=prof[kb],k3_within_4=bool(prof[3.0]-prof[kb]<4),cpl_delta=float(base['cpl']['chi2']-L))
d=out['V1']['delta_chi2']; out['grade_V1']='favoured' if d<=-4 else ('excluded' if d>=9 else 'inconclusive')
json.dump(out,open('ccbh.json','w'),indent=1); print(json.dumps({k:v for k,v in out.items() if k!='V2_profile'},indent=1))
