import numpy as np
from scipy.integrate import quad
psi=lambda z:0.015*(1+z)**2.7/(1+((1+z)/2.9)**5.6)
H=lambda z:np.sqrt(0.31*(1+z)**3+0.69)
cum=lambda z:quad(lambda x:psi(x)/(H(x)*(1+x)),z,30)[0]
R=lambda z,w0,wa:(1+z)**(3*(1+w0+wa))*np.exp(-3*wa*z/(1+z))
fits={'Pantheon+':(-0.838,-0.62),'Union3':(-0.667,-1.09),'DESY5':(-0.752,-0.86)}
for name,f in [('M1 rate',lambda z:psi(z)/psi(0)),('M2 total',lambda z:cum(z)/cum(0))]:
  ok=True; out=[]
  for z in [0.5,1,2]:
    d=[R(z,*v) for v in fits.values()]; lo,hi=min(d)-0.3,max(d)+0.3; m=f(z)
    out.append(f'z={z}: model {m:.2f} vs DESI {min(d):.2f}-{max(d):.2f}'); ok&=lo<=m<=hi
  print(name,'PASS' if ok else 'FAIL'); [print('  ',o) for o in out]
