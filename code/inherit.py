import numpy as np, json
from scipy.integrate import solve_ivp
from bounce import hn,Tmax,MP,f
beta=10**-1.138952; d=1e-3
def rhs(N,y): T=y[0]; h=np.sqrt(max(f(T),0)); return [T*(-1+beta*h**3/(3*hn*T**3))]
Ns=np.linspace(0,62,6201); s=solve_ivp(rhs,[0,62],[(1-d)*Tmax],t_eval=Ns,method='LSODA',rtol=1e-11,atol=1e-40)
T=s.y[0]; lnS=3*Ns+3*np.log(T/T[0])
Hs=np.sqrt(np.maximum(f(T),0)); eps=-np.gradient(np.log(np.maximum(Hs,1e-300)),Ns); i0=np.where(eps<1)[0][0]; ie=i0+np.where(eps[i0:]>=1)[0][0]
lnD=lnS[ie]-lnS[0]; D10=lnD/np.log(10); I1=10/np.exp(lnD)>=6.1e-10
# latest crossing: need exp(lnS[ie]-lnS[j]) <= 10/6.1e-10
need=np.log(10/6.1e-10); ok=np.where(lnS[ie]-lnS[:ie+1]<=need)[0]; jlate=ok[0]
print('inflation ends at N=%.2f (T_end %.2e GeV); dilution S_end/S_bounce = 10^%.1f'%(Ns[ie],T[ie]*MP,D10))
print('max inherited eta after inflation = 10 / 10^%.1f = 10^%.1f   (needed 6.1e-10)'%(D10,1-D10))
print('matter crossing must happen within the last %.2f e-folds of inflation (N >= %.2f of %.2f) to survive with eta_0 = 10'%(Ns[ie]-Ns[jlate],Ns[jlate],Ns[ie]))
print('I1',I1); json.dump(dict(log10D=D10,I1=bool(I1),last_efolds=float(Ns[ie]-Ns[jlate])),open('inherit_results.json','w'))
