# S59 ripple: strain on a triangle of three strands -> neutrino mixing (paper check before registering SEA-P13)
import numpy as np
from math import *
F=np.exp(2j*pi*np.outer(range(3),range(3))/3)/sqrt(3)
r=np.array([[cos(radians(a)),sin(radians(a))] for a in(90,210,330)])
def links(psi):   # transverse strain at orientation psi (0 = up-down/plus, 45 = diagonal/cross): relative length change of each link
    E=np.array([[cos(2*radians(psi)),sin(2*radians(psi))],[sin(2*radians(psi)),-cos(2*radians(psi))]])
    L=np.zeros((3,3))
    for i in range(3):
        for j in range(3):
            if i!=j:
                n=(r[j]-r[i])/np.linalg.norm(r[j]-r[i]);L[i,j]=n@E@n
    return L
e0=np.array([1,0,0.]);s=np.array([0,1,1])/sqrt(2);d=np.array([0,1,-1])/sqrt(2)
for p in(0,45):print('strain',p,'links lone-1 %+.3f lone-2 %+.3f pair %+.3f'%(links(p)[0,1],links(p)[0,2],links(p)[1,2]))
def solve(k,m=(.36,8.66,50.3),psi=45):
    H=m[0]*np.outer(s,s)+m[1]*np.outer(e0,e0)+m[2]*np.outer(d,d)+k*links(psi)/(sqrt(2)*.8660254)
    w,V=np.linalg.eigh(H);o=np.argsort(abs(w));V=V[:,o];U=F.conj().T@V;a=abs(U)**2
    J=(U[0,0]*U[1,1]*U[0,1].conj()*U[1,0].conj()).imag;s13=a[0,2];s12=a[0,1]/(1-s13);s23=a[1,2]/(1-s13)
    den=sqrt(s12*(1-s12)*s23*(1-s23)*s13)*(1-s13);return s12,s13,s23,J/den if den else 0
from scipy.optimize import brentq
for n,m in(('P6 masses',(.36,8.66,50.3)),('P11 masses',(2.25,8.95,50.2))):
    k=brentq(lambda x:solve(x,m)[1]-.02215,.1,20);print(n,'push %.1f meV ->'%k,'s12 %.4f s13 %.5f s23 %.3f sin(delta) %+.3f'%solve(k,m),'| flipped: sin(delta) %+.3f'%solve(-k,m)[3])
A=np.array([solve(k*sqrt(2)*sin(x),m) for x in np.linspace(0,2*pi,400,endpoint=False)]);J=A[:,3]*np.sqrt(A[:,1])
print('passing ripple: mean s13 %.4f, mean CP effect %+.1e'%(A[:,1].mean(),np.nanmean(J)))
print('same push on electron: mixing ~ %.0e'%(k*1e-3/105.7e6))
