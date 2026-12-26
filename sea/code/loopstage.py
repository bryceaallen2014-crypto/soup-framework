import numpy as np
from math import *
e,mu,tau,st=.51099895,105.6583755,1776.93,.09
Q=lambda t:(e+mu+t)/(sqrt(e)+sqrt(mu)+sqrt(t))**2
sQ=abs(Q(tau+st)-Q(tau-st))/2;hi=Q(tau)+2*sQ-2/3;tol=sqrt(3*max(hi,0))
print('Q %.7f +- %.1e  tolerance eps %.4f'%(Q(tau),sQ,tol))
D=47.;rng=np.random.default_rng(0)
def eps(b):   # mu=T=1 (the lightest causal thread), stage weight = int e^y dy
    w=np.array([exp(b[i+1])-exp(b[i]) for i in range(3)]);return np.std(w/w.mean()),w
print('equal thirds of the depth: weights rel. to 3D stage',eps([0,D/3,2*D/3,D])[1]/eps([0,D/3,2*D/3,D])[1][0],'eps',eps([0,D/3,2*D/3,D])[0],'(max possible %.4f)'%sqrt(2))
n=200000;ok=0
for a,b in np.sort(rng.uniform(0,D,(n,2)),1): ok+=eps([0,a,b,D])[0]<=tol
print('K1 share of random splits passing',ok/n)
y1=log(1+(e**0*0+exp(D)-1)/3);y2=log(1+2*(exp(D)-1)/3)
print('split that would be equal: 3D stage 0-%.3f, bulk %.3f-%.3f, 2D %.3f-47'%(y1,y1,y2,y2))
# K3: three point stages spread evenly over depth s
s=np.linspace(0,.1,100001);ee=np.array([np.std(np.array([1,exp(x/2),exp(x)])/np.mean([1,exp(x/2),exp(x)])) for x in s[::10]])
print('K3 max depth spread',s[::10][ee<=tol].max(),'curvature lengths of 47')
