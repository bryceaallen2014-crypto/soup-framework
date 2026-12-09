"""Zero-point field for the lattice Klein-Gordon sea: each mode gets mean energy hbar*w_k/2 (hbar=1), random phases."""
import numpy as np
from field import Sea
def omega_k(sea):
    k=2*np.pi*np.fft.fftfreq(sea.N,d=sea.dx); kx,ky=np.meshgrid(k,k,indexing='ij')
    return np.sqrt((4/sea.dx**2)*(np.sin(kx*sea.dx/2)**2+np.sin(ky*sea.dx/2)**2)+1.0)
def fill(sea,seed,hbar=1.0):
    rng=np.random.default_rng(seed); w=omega_k(sea); dA=sea.dx**2
    def shaped(amp):
        F=np.fft.fft2(rng.normal(0,1,(sea.N,sea.N)),norm='ortho')*amp; return np.fft.ifft2(F,norm='ortho').real
    sea.phi=shaped(np.sqrt(hbar/(2*dA*w))); sea.pi=shaped(np.sqrt(hbar*w/(2*dA)))
    return w
def field_energy(sea):
    w=omega_k(sea); dA=sea.dx**2; P=np.fft.fft2(sea.pi,norm='ortho'); F=np.fft.fft2(sea.phi,norm='ortho')
    return 0.5*dA*(np.abs(P)**2+w**2*np.abs(F)**2).sum(), (w/2).sum()
if __name__=="__main__":
    from field import run
    sea=Sea(N=192,sponge=0); sea.damp[:]=0; fill(sea,0)
    E,target=field_energy(sea); print('field energy %.1f  target sum(hbar w/2) %.1f  ratio %.3f'%(E,target,E/target))
    out,sea=run(0.0,0.0,g=0.0,T=200,sea=sea); E2,_=field_energy(sea); print('after free evolution (g=0, T=200): ratio %.3f'%(E2/target))
