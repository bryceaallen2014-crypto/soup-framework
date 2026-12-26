# S59 brainstorm (NOT a pre-declared test): which disturbance tilts the "lone strand + pair" neutrino pattern the right way?
import numpy as np
from math import *
F=np.exp(2j*pi*np.outer(range(3),range(3))/3)/sqrt(3)   # columns: strand waves; column 0 taken as the electron (a CHOICE, 1 of 3)
e0=np.array([1,0,0.]);s=np.array([0,1,1])/sqrt(2);d=np.array([0,1,-1])/sqrt(2)
def obs(V):
    U=F.conj().T@V;a=abs(U)**2;s13=a[0,2];s12=a[0,1]/(1-s13);s23=a[1,2]/(1-s13)
    J=(U[0,0]*U[1,1]*U[0,1].conj()*U[1,0].conj()).imag
    c=sqrt((1-s12)*(1-s23))*(1-s13);den=c*sqrt(s12*s23*s13);return s12,s13,s23,(J/den if den>1e-9 else 0)
M=dict(s12=(.3036,.0064),s13=(.02215,.00057),s23=(.470,.017))
def show(n,V):
    o=obs(V);print('%-46s'%n,'s12 %.4f (%+.1f) s13 %.5f (%+.1f) s23 %.3f (%+.1f) sin(delta) %+.2f'%(o[0],(o[0]-.3036)/.0064,o[1],(o[1]-.02215)/.00057,o[2],(o[2]-.47)/.017,o[3]))
show('no tilt',np.array([s,e0,d]).T)
t=asin(sqrt(3*.02215));show('lone strand leans to one of the pair, %.2f deg'%degrees(t),np.array([s,cos(t)*e0-sin(t)*d,cos(t)*d+sin(t)*e0]).T)
t=asin(sqrt(1.5*.02215));show('pair unequal, %.2f deg'%degrees(t),np.array([cos(t)*s-sin(t)*d,e0,cos(t)*d+sin(t)*s]).T)
# leftover circulation: add k*i(C-C^T) to a neutrino matrix with masses .36, 8.66, 50.3 meV
C=np.roll(np.eye(3),1,0);H0=.36*np.outer(s,s)+8.66*np.outer(e0,e0)+50.3*np.outer(d,d)
for k in(2,5,10):
    w,V=np.linalg.eigh(H0+k*1j*(C-C.T));V=V[:,np.argsort(abs(w))];show('leftover circulation %d meV'%k,V)
print('electron-side tilt allowed by lepton masses: %.4f rad; needed ~0.2'%(.00346/(.5802-.0403)))
