import numpy as np
from scipy.optimize import brentq
d21=7.49e-5; d31=2.513e-3
ms=lambda m1: np.array([m1,np.sqrt(m1**2+d21),np.sqrt(m1**2+d31)])
rhoL=2.584e-11  # eV^4
L=64*np.pi**2
def koide_params(m1,signs=(-1,1,1)):
    s=np.sqrt(ms(m1))*np.array(signs)
    A=s.mean(); c=s/A-1   # = sqrt2 cos(delta+2pi k/3) for some labelling
    # recover amplitude & phase from Z3 Fourier component
    k=np.arange(3); z=(c*np.exp(-2j*np.pi*k/3)).sum()*2/3
    return A,abs(z),np.angle(z)
def V(delta,A,amp):
    k=np.arange(3); m=(A*(1+amp*np.cos(np.atleast_1d(delta)[:,None]+2*np.pi*k/3)))**2
    return (m**4).sum(1)/L
for m1 in [0.364e-3,1.0e-3,1.3e-3,2.25e-3]:
    A,amp,ph=koide_params(m1)
    # model: amplitude fixed (Koide amp = sqrt2 when Q=2/3); twist delta is the field
    d=np.linspace(0,2*np.pi,4001); v=V(d,A,amp)
    i=np.argmin(np.abs(((d-ph+np.pi)%(2*np.pi))-np.pi))
    print('m1 %.3f meV: A^2=%.2f meV amp=%.3f(sqrt2=1.414) dV=%.2e eV^4 = %.2f rhoL ; today V-Vmin=%.2f of height; dV^(1/4)=%.2f meV'%(
        m1*1e3,A**2*1e3,amp,v.max()-v.min(),(v.max()-v.min())/rhoL,(V(ph,A,amp)[0]-v.min())/(v.max()-v.min()),(v.max()-v.min())**.25*1e3))
