import numpy as np
from math import *
from scipy.optimize import minimize
C=np.roll(np.eye(3),1,0);rng=np.random.default_rng(0)
U=np.array([1.23e-3,.62,168.3]);D=np.array([2.67e-3,.0532,2.84]);E=np.array([.4831,101.77,1728.6])
def S(M,ph,d1,d2,a=1.0):   # a = fluid/cup power
    z=sqrt(abs(a)/2)*np.exp(1j*ph/3);return M*(np.eye(3)+np.diag([d1,d2,-d1-d2])+z*C+np.conj(z)*C.T)
def eig(*p):
    w,V=np.linalg.eigh(S(*p));o=np.argsort(abs(w));return w[o]**2,V[:,o]
# 1. independent brute-force: can balanced legs + any strand inequality reproduce the three masses?
for n,m in(('up',U),('down',D),('leptons',E)):
    f=lambda p:np.sum((np.log(eig(p[0],p[1],p[2],p[3])[0]+1e-15)-np.log(m))**2);b=9e9;x=None
    for _ in range(150):
        r=minimize(f,[sqrt(m[2])/2.4,rng.uniform(-4,4),*rng.normal(0,.7,2)],method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-10,fatol=1e-13))
        if r.fun<b:b,x=r.fun,r.x
    print('balanced legs,',n,'best log-mismatch %.2e'%b,'masses',np.round(eig(*x)[0],5),'target',m)
# 2. exploration (post hoc): fluid power free, how little strand inequality gives the measured CKM?
T=np.log([.225,.0418,.0037,3.1e-5])
def ckm(p):
    mu,Vu=eig(*p[:5]);md,Vd=eig(*p[5:]);V=Vu.conj().T@Vd;a=abs(V)
    J=abs((V[0,1]*V[1,2]*V[0,2].conj()*V[1,1].conj()).imag)
    return mu,md,np.array([a[0,1],a[1,2],a[0,2],J])
from scipy.optimize import least_squares
def res(p,w):
    mu,md,v=ckm(p);return np.r_[1e2*(np.log(mu+1e-15)-np.log(U)),1e2*(np.log(md+1e-15)-np.log(D)),1e2*(np.log(v+1e-12)-T),w*np.array([p[2],p[3],p[2]+p[3],p[7],p[8],p[7]+p[8]])]
best=None;ok=[]
for _ in range(400):
    p=np.array([sqrt(168.3)/2.8,rng.choice([-1,1])*.155,*rng.normal(0,.1,2),1.66,sqrt(2.84)/2.55,rng.choice([-1,1])*.3,*rng.normal(0,.1,2),1.244])
    for w in(.1,.1):p=least_squares(res,p,args=(w,),xtol=1e-14,ftol=1e-14,max_nfev=600).x
    mu,md,v=ckm(p)
    if np.max(abs(np.r_[np.log(mu/U),np.log(md/D),np.log(v)-T]))>.02: continue
    c=p[2]**2+p[3]**2+(p[2]+p[3])**2+p[7]**2+p[8]**2+(p[7]+p[8])**2;ok.append(c)
    if best is None or c<best[0]:best=(c,p)
print('exploration: fits found',len(ok),'of 400')
p=best[1];mu,md,v=ckm(p);rm=lambda a,b:sqrt((a*a+b*b+(a+b)**2)/3)
print('exploration: V_us V_cb V_ub J',np.round(v,6),'masses',np.round(mu,4),np.round(md,4));print('  strand inequality rms: up %.4f down %.4f; fluid/cup up %.3f down %.3f'%(rm(p[2],p[3]),rm(p[7],p[8]),p[4],p[9]))
