import numpy as np
from math import pi,sqrt
C=np.roll(np.eye(3),1,0);I=np.eye(3)
def S(phi,x=0,d=None):
    p1,p2=(1+x)/2,(1-x)/2;c=C*np.exp(1j*phi/3);A=I+sqrt(p1)*c+sqrt(p2)*c.conj().T
    return A if d is None else A+np.diag(d)
rng=np.random.default_rng(0)
F=np.exp(2j*pi*np.outer(range(3),range(3))/3)/sqrt(3)
w=0
for _ in range(500):
    M=S(rng.uniform(0,2*pi),rng.uniform(-.9,.9));a=rng.normal(size=3);D=a[0]*I+a[1]*C+a[2]*C.T   # any strand-symmetric light coupling
    for X in(M,D):
        T=F.conj().T@X@F;w=max(w,abs(T-np.diag(np.diag(T))).max())
print('M1 largest off-diagonal element %.1e'%w)
eps=.0049;m=0
for _ in range(20000):
    d=rng.normal(size=3);d-=d.mean();d*=eps/sqrt((d**2).mean());T=F.conj().T@np.diag(d)@F;m=max(m,abs(T[0,1]))
print('M2 largest element with unequal strands %.5f'%m)
al,GF,BR=1/137.036,1.1663787e-5,1.5e-13
L=lambda c:(2*192*pi**3*al*c*c/(GF**2*BR))**.25  # both helicities
print('   lowest strand scale: %.0f TeV (muon-mass dipole), %.0f TeV (worst case); fully unequal strands: %.0f TeV'%(L(m)/1e3,L(m*174/.10566)/1e3,L(1)/1e3))
print('   rate if strands sit at the grain: BR ~ %.0e'%(BR*(L(m*174/.10566)/5.8e18)**4))
V=[]
for _ in range(200):
    Ms=[]
    for ph in rng.uniform(0,2*pi/3,2)*1.0:
        ev,U=np.linalg.eigh(S(ph)@S(ph).conj().T);Ms.append(U)
    V.append(np.sort(abs(Ms[0].conj().T@Ms[1]).ravel())[:6].max())
print('M3 largest mixing beyond relabelling %.1e (measured: 0.225 quarks, ~0.7 leptons)'%np.max(V))
