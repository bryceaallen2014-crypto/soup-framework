import numpy as np
from math import pi
from scipy.optimize import minimize
Q=lambda s:(s**2).sum(-1)/s.sum(-1)**2
# C1: search all zero-diagonal 3x3 matrices for unitary ones
rng=np.random.default_rng(0);off=[(i,j) for i in range(3) for j in range(3) if i!=j]
def mk(x):
    S=np.zeros((3,3),complex)
    for n,(i,j) in enumerate(off):S[i,j]=x[2*n]+1j*x[2*n+1]
    return S
f=lambda x:np.linalg.norm(mk(x).conj().T@mk(x)-np.eye(3))**2
sol=[r.x for r in(minimize(f,rng.normal(size=12),tol=1e-14) for _ in range(200)) if r.fun<1e-10]
A=[np.round(abs(mk(x)),3) for x in sol];kinds={tuple(a.ravel()) for a in A}
print('C1 lossless black solutions',len(sol),'of 200; distinct |S| patterns:');[print(np.array(k).reshape(3,3)) for k in kinds]
ph=np.array([np.sort(np.angle(np.linalg.eigvals(mk(x)))) for x in sol]);gap=np.diff(np.c_[ph,ph[:,0]+2*pi],axis=1)
print('C2 spacing of waves / (2pi/3): min %.5f max %.5f'%(gap.min()/(2*pi/3),gap.max()/(2*pi/3)))
t=np.linspace(0,2*pi,2001)[:,None]/3+2*pi*np.arange(3)/3;w=np.exp(1j*t)
for n,s in(('R1',1+w.real),('R2',abs(1+w)),('R3',abs(1+w)**2)):q=Q(s);print('C3',n,'Q over all twists %.4f - %.4f (need 0.6667)'%(q.min(),q.max()))
C=np.roll(np.eye(3),1,0)*np.exp(1j*.2222);H=(C+C.conj().T)/2**.5
print('C4 row power',(abs(H)**2).sum(1),'Q %.6f'%Q(1+np.linalg.eigvalsh(H)),'|waves| (lossless needs 1,1,1)',np.round(abs(np.linalg.eigvalsh(H)),3))
print('   power carried when all strands run together, over all twists: %.2f - %.2f'%((2*np.cos(t)**2).min(),(2*np.cos(t)**2).max()))
