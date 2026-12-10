"""v247 (see destep_predeclared.md): light-cone vacuum-energy step at z_w, amplitude D."""
import numpy as np, json, sys
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
import cosmo
from cosmo import Model, C
def make(p):
    h,ob,oc,zw,D=p
    M=Model('lcdm',[h,ob,oc])
    if not (0.05<zw<3.5 and -0.95<D<5): M.ok=False; return M
    z=M.zg; step=0.5*(1+np.tanh((z-zw)/0.01))
    M.de=M.ODE*(1+D*step); M.E=np.sqrt(M.Or*(1+z)**4+M.Om*(1+z)**3+M.de)
    chi=cumulative_trapezoid(1/M.E,z,initial=0)*C/(100*h); M.chi=interp1d(z,chi,kind='cubic'); M.Ei=interp1d(z,M.E,kind='cubic')
    return M
def chi2(p):
    try:
        M=make(p); return M.chi2(('bao','cmb','sn')) if M.ok else 1e10
    except Exception: return 1e10
base=json.load(open('zas_baselines.json'))
L=base['lcdm']['chi2']; x0=base['lcdm']['x']
zgrid=np.round(np.concatenate([np.linspace(0.1,1.0,10),np.linspace(1.1,3.0,20)]),3)
prof={}
for zw in zgrid:
    best=None
    for D0 in (0.05,-0.05,0.3):
        f=lambda q: chi2([q[0],q[1],q[2],zw,q[3]])
        r=minimize(f,x0+[D0],method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-4,'maxiter':3000,'maxfev':4000})
        if best is None or r.fun<best.fun: best=r
    prof[float(zw)]=dict(chi2=float(best.fun),D=float(best.x[3]),x=list(map(float,best.x)))
    print(zw,round(L-best.fun,3),round(best.x[3],4),flush=True)
bz=min(prof,key=lambda k:prof[k]['chi2']); b=prof[bz]
out=dict(lcdm_chi2=L,cpl_improvement=L-base['cpl']['chi2'],profile=prof,best=dict(zw=bz,D=b['D'],improvement=L-b['chi2']))
# S3 bound: for z_w in [0.8,2.0], scan D to find delta chi2 = 3.84 above that z_w's minimum
bounds={}
if L-b['chi2']<6.2:
    for zw in (0.8,1.0,1.3,1.6,2.0):
        zk=min(prof,key=lambda k:abs(k-zw)); m=prof[zk]
        def prof_D(D):
            f=lambda q: chi2([q[0],q[1],q[2],zk,D]); r=minimize(f,m['x'][:3],method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-4,'maxiter':2000})
            return r.fun
        Ds=np.linspace(m['D'],m['D']+1.0,41); up=None
        for D in Ds:
            if prof_D(D)-m['chi2']>3.84: up=float(D); break
        Ds=np.linspace(m['D'],max(m['D']-1.0,-0.9),41); lo=None
        for D in Ds:
            if prof_D(D)-m['chi2']>3.84: lo=float(D); break
        bounds[str(zk)]=dict(best_D=m['D'],D_95=[lo,up]); print("bound",zk,bounds[str(zk)],flush=True)
out['S3_bounds']=bounds
out['grades']=dict(S1=bool(L-b['chi2']>=6.2),S2=bool(b['D']>0 and 0.8<=bz<=2.0))
json.dump(out,open('destep.json','w'),indent=1); print(json.dumps({k:v for k,v in out.items() if k!='profile'},indent=1))
