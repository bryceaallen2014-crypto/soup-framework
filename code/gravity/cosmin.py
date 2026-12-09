import numpy as np, json
from scipy.optimize import brentq
MP=1.22089e19
def model(h,Om,soup,gfac=1.0):
    Or=4.18e-5/h**2; H0=h*2.1332e-42  # GeV
    if soup:
        d=json.load(open('de_history.json')); z=np.array(d['z']); de=np.array(d['de'])
        ODE=1-Om-Or; Ob=0.02237/h**2
        ag=np.logspace(-4,0,4000); zg=1/ag-1
        y=ODE*np.interp(zg,z,de,right=0.0)
        dy=np.gradient(y,ag); integ=np.cumsum((ag**3*dy)[::-1]*np.gradient(ag)[::-1])[::-1]
        u0=Om-Ob; u=u0+integ   # comoving DM
        def E2(a):
            a=np.atleast_1d(a); yy=np.interp(a,ag,y,left=0); uu=np.interp(a,ag,u,left=u[0])
            return Or*np.where(a<1e-4,gfac,1)/a**4 + (Ob+uu)/a**3 + yy
    else:
        def E2(a):
            a=np.atleast_1d(a); return Or*np.where(a<1e-4,gfac,1)/a**4+Om/a**3+(1-Om-Or)
    return H0,E2,Or
def mu(V14,h,Om,soup,gfac=1.0):
    H0,E2,Or=model(h,Om,soup,gfac)
    Hinf=np.sqrt(8*np.pi*V14**4/(3*MP**2))
    aX=(Or*gfac*H0**2/Hinf**2)**0.25  # deep radiation era
    a=np.linspace(0.2,1.0,20001); aH=a*np.sqrt(E2(a)); i=np.argmin(aH)
    amin=a[i]; aHmin=aH[i]*H0
    return np.log(aX*Hinf/aHmin)/(6*np.pi**2), amin
def Vreq(h,Om,soup,gfac=1.0):
    return np.exp(brentq(lambda L: mu(np.exp(L),h,Om,soup,gfac)[0]-1, np.log(1e3), np.log(1e19)))
R={}
for name,(h,Om,s) in {'LCDM':(0.674,0.315,False),'soup':(0.6864,0.308,True)}.items():
    m,amin=mu(1.16e15,h,Om,s); V=Vreq(h,Om,s); Vg=Vreq(h,Om,s,0.386)
    R[name]=dict(mu_at_1p16e15=m,z_accel_onset=1/amin-1,V14_required_GeV=V,
                 r_implied=0.01*(V/1.04e16)**4,V14_required_gstar_GeV=Vg,r_implied_gstar=0.01*(Vg/1.04e16)**4)
L,S=R['LCDM'],R['soup']
R['C1']='PASS' if 1/3<L['V14_required_GeV']/1.16e15<3 else 'FAIL'
ratio=S['V14_required_GeV']/L['V14_required_GeV']
R['C2']=dict(dmu=S['mu_at_1p16e15']-L['mu_at_1p16e15'],V_ratio=ratio,
             verdict='PASS' if abs(S['mu_at_1p16e15']-L['mu_at_1p16e15'])<0.002 and 0.72<ratio<1.21 else 'FAIL')
R['C3']=dict(r_pred=S['r_implied'],r_pred_gstar=S['r_implied_gstar'],falsifier='B-mode detection r>1e-3')
json.dump(R,open('cosmin.json','w'),indent=1,default=float); print(json.dumps(R,indent=1,default=float))
