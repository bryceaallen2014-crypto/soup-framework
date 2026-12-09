# setup: calibrate a narrow Gaussian barrier to 50% transmission at k0 = 5 (1D)
import numpy as np
from scipy.optimize import brentq
n=1024; Lx=320; dx=Lx/n; x=(np.arange(n)-n/2)*dx; k=2*np.pi*np.fft.fftfreq(n,dx); k0=5.0; s=0.3
def T(V0):
    psi=np.exp(-(x+40)**2/(2*4**2)+1j*k0*x); psi/=np.sqrt((abs(psi)**2).sum()*dx)
    V=V0*np.exp(-x**2/(2*s**2)); dt=0.005; half=np.exp(-0.5j*k**2*dt/2)
    for _ in range(int(16/dt)):
        psi=np.fft.ifft(half*np.fft.fft(psi)); psi*=np.exp(-1j*V*dt); psi=np.fft.ifft(half*np.fft.fft(psi))
    return (abs(psi[x>0])**2).sum()*dx
V0=brentq(lambda v: T(v)-0.5,1,100,xtol=1e-3); print('V0',V0,'T',T(V0)); open('bell_V0b.txt','w').write(str(V0))
