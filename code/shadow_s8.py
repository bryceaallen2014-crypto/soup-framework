"""Shadow flagship fitted with an S8 prior (0.82 +/- 0.02) so the dark-matter exchange cannot run away."""
import sys, json, numpy as np, cosmo, shadow
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
S8_MEAN,S8_SIG=0.82,0.02
def S8_of(M,h):
    # growth with the model's background; sigma8 normalized to the LCDM-equivalent early amplitude (sigma8_LCDM=0.811 at the same early state)
    def bg(a,M=M):
        if M is None: return None
        Y=M.s.sol(np.log(a)); u=Y[3]; return np.sqrt(M.Or/a**4+(M.Ob_+u)/a**3+max(Y[1],0)),u/a**3,M.Ob_/a**3
    def grow(bgf):
        def rhs(x,s):
            dc,db,y=s; a=np.exp(x); E,rc,rb=bgf(a); return [-y/E,-y/E,(-2*E*y-1.5*(rc*dc+rb*db))/E]
        a0=1e-3; E0=bgf(a0)[0]; return solve_ivp(rhs,[np.log(a0),0],[a0,a0,-E0*a0],rtol=1e-7,atol=1e-12)
    sM=grow(bg); E,rc,rb=bg(1.0); dM=(rc*sM.y[0,-1]+rb*sM.y[1,-1])/(rc+rb)
    L=cosmo.Model('lcdm',[M.h,M.ob,M.oc]); Ob=(M.ob+0.000645)/M.h**2; Oc=M.oc/M.h**2
    bgL=lambda a:(float(L.Ei(1/a-1)),Oc/a**3,Ob/a**3); sL=grow(bgL); dL=(Oc*sL.y[0,-1]+Ob*sL.y[1,-1])/(Oc+Ob)
    s8=0.811*dM/dL; return s8*np.sqrt((rc+rb)/0.3), rc+rb
def obj(p):
    try:
        m=shadow.Shadow(p)
        if not m.ok: return 1e10
        c=m.chi2(); s8,_=S8_of(m,p[0]); return c+((s8-S8_MEAN)/S8_SIG)**2
    except Exception: return 1e10
if __name__=='__main__':
    cat=sys.argv[1]
    if cat!='pantheon': cosmo.set_sn(cat)
    best=None
    for st in [[7.03,1.04,3.98],[4.0,1.4,2.0],[10.0,0.8,5.0]]:
        r=minimize(obj,[0.6801,0.0223,0.1221]+st,method='Nelder-Mead',options={'xatol':1e-4,'fatol':1e-2,'maxiter':700})
        if best is None or r.fun<best.fun: best=r
    m=shadow.Shadow(best.x); s8,Om0=S8_of(m,best.x[0]); c=m.chi2()
    zz=np.linspace(0,3,301); de=np.interp(zz,m.zg,m.de)/m.de[0]; i=int(np.argmax(de))
    print(json.dumps(dict(cat=cat,total=best.fun,chi2_data=c,S8=s8,Om0=Om0,x=list(best.x),dm_change_pct=100*(m.Oc0/m.Oce-1),peak=float(de[i]),zpeak=float(zz[i]),de_z2=float(np.interp(2,zz,de)))),flush=True)
