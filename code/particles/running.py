import numpy as np, json
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
MZ=91.1876; th={'b':4.18,'c':1.27,'t':172.5}
def b(nf): return (33-2*nf)/(12*np.pi), (153-19*nf)/(24*np.pi**2)
def nf_at(mu): return 3+(mu>th['c'])+(mu>th['b'])+(mu>th['t'])
def run(a0,mu0,mu1):
    # piecewise in nf, d a/d ln mu = -2(b0 a^2 + b1 a^3)
    pts=sorted([mu0,mu1]+[m for m in th.values() if min(mu0,mu1)<m<max(mu0,mu1)])
    if mu1<mu0: pts=pts[::-1]
    a=a0
    for x,y in zip(pts[:-1],pts[1:]):
        nf=nf_at(np.sqrt(x*y)); b0,b1=b(nf)
        a=solve_ivp(lambda t,A:-2*(b0*A**2+b1*A**3),[np.log(x),np.log(y)],[a],rtol=1e-10,atol=1e-14).y[0,-1]
    return a
def Lam3(aMZ):
    a2=run(aMZ,MZ,2.0); b0,b1=b(3)
    # 2-loop Lambda (nf=3) from alpha at 2 GeV
    f=lambda L: run(aMZ,MZ,2.0)-0  # placeholder
    return 2.0*np.exp(-1/(2*b0*a2))*(b0*a2)**(-b1/(2*b0**2))
out={}
for name,M in (('Planck',1.221e19),('reduced_Planck',2.435e18)):
    inv=[1/run(a,MZ,M) for a in (0.1171,0.1180,0.1189)]
    out[name]=dict(alpha_inv=inv[1],range=[inv[2],inv[0]])
    # sensitivity: change alpha_inv at M so Lambda3 changes by x2
    def L_from_inv(ainv): return Lam3(run(1/ainv,M,MZ))
    L0=L_from_inv(inv[1])
    up=brentq(lambda x:L_from_inv(x)-L0/2,inv[1],inv[1]+3); dn=brentq(lambda x:L_from_inv(x)-2*L0,inv[1]-1.5,inv[1])
    out[name].update(Lambda3_GeV=L0,length_fm=0.197327/L0,alpha_inv_window_factor2=[dn,up])
    out[name]['numerology']={k:dict(value=v,Lambda3_GeV=float(L_from_inv(v)),factor=float(L_from_inv(v)/L0)) for k,v in
        {'16pi':16*np.pi,'4pi^2':4*np.pi**2,'48':48.0,'64':64.0}.items()}
print(json.dumps(out,indent=1,default=float)); json.dump(out,open('running.json','w'),indent=1,default=float)
