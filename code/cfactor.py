import numpy as np
from scipy.optimize import brentq
rhoL=2.584e-11; m3=0.0501; v=246e9  # eV
def V(m,M):  # one Majorana neutrino, one loop (Coleman-Weinberg), cut off at its heavy partner mass M
    return -(1/(32*np.pi**2))*m**4*(np.log(m**2/M**2)-1.5)
phi=np.linspace(0,np.pi,2001)
print('ratio b/a | heavy partner M (GeV) | log | mean m1 needed (meV) | m1 range over twist (meV) | c')
for r in [1.0,0.5,0.2]:
    for y in [1.0,0.1,0.01]:
        def height(abar):
            a=abar/(1+r); b=r*a
            m=np.abs(a+b*np.exp(1j*phi))
            M=y**2*v**2/abar          # seesaw partner for this mass scale
            Vv=V(np.maximum(m,1e-30),M); return Vv.max()-Vv.min(),M,(m.min(),m.max())
        abar=brentq(lambda x: height(x)[0]-rhoL,1e-6,1e-1)
        h,M,(lo,hi)=height(abar)
        mid=(lo+hi)/2
        c=rhoL*16*np.pi**2/(mid**2*m3**2)
        print('%4.1f | %.1e | %5.1f | %.2f | %.2f-%.2f | %.1f'%(r,M/1e9,np.log(M**2/abar**2),mid*1e3,lo*1e3,hi*1e3,c))
