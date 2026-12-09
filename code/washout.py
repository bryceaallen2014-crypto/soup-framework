import numpy as np, json
from scipy.integrate import solve_ivp
from scipy.special import kn
from scipy.optimize import brentq
def kappa(K,eps=1.0):
    def f(z,y):
        N,A=y; Ne=0.375*z*z*kn(2,z); D=K*z*kn(1,z)/kn(2,z); W=0.25*K*z**3*kn(1,z)
        return [-D*(N-Ne), -eps*D*(N-Ne)-W*A]
    z0=0.01; s=solve_ivp(f,[z0,200],[0.375*z0*z0*kn(2,z0),0],method='Radau',rtol=1e-8,atol=1e-14)
    return abs(s.y[1,-1])/(eps*0.75)
def fit(K): zB=2+4*K**0.13*np.exp(-2.5/K); return (2/(K*zB))*(1-np.exp(-K*zB/2))
C1=True
for K in [10,100,1000]:
    k=kappa(K); f=fit(K); ok=abs(k/f-1)<=0.3; C1&=ok; print('K',K,'kappa num %.3e fit %.3e ratio %.2f %s'%(k,f,k/f,ok))
target=1.5e-10/3.42e-5
Ks=brentq(lambda lK: np.log(kappa(10**lK))-np.log(target),2,6,xtol=1e-3); Ks=10**Ks
Mstar=1.22e19/(1.66*np.sqrt(106.75)*Ks)
print('target kappa %.2e -> K* = %.3g  -> knot mass/temperature scale M* = %.2e GeV (= %.1e M_P)'%(target,Ks,Mstar,Mstar/1.22e19))
print('C1',C1); json.dump(dict(C1=bool(C1),target=target,Kstar=Ks,Mstar=Mstar),open('washout_results.json','w'))
