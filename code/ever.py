"""Everpresent Lambda: Lambda(t) = alpha * W(V)/V, V = past light-cone 4-volume, W Brownian in V.
Units: time in 1/H100 (H100 = 100 km/s/Mpc); Friedmann H^2 = wr/a^4 + wm/a^3 + lam, lam = Lambda/3."""
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
import cosmo
NX=1500
from scipy.integrate import quad
IRAD=quad(lambda u: u**1.5*(1-u**0.5)**3,0,1)[0]
X=np.linspace(np.log(1e-8),0,NX)
def history(alpha, wb, wc, xi):
    wr=2.469e-5*(1+0.2271*cosmo.NEFF); wm=wb+wc+0.000645
    a=np.exp(X); lam=np.zeros(NX); t=np.zeros(NX); eta=np.zeros(NX)
    t[0]=a[0]**2/(2*np.sqrt(wr)); eta[0]=a[0]/np.sqrt(wr)
    V=4*np.pi/3*8*t[0]**4*IRAD; W=np.sqrt(V)*xi[0]   # radiation-era past volume before the grid starts
    lam[0]=alpha*W/V/3
    a3dt=np.zeros(NX)
    def V0rad(i):  # contribution of the pre-grid era (t<t0) to the past volume at step i
        tp=np.linspace(0,t[0],200)[1:]; ap=np.sqrt(2*np.sqrt(wr)*tp); etap=2*tp/ap
        return 4*np.pi/3*np.trapezoid(ap**3*(eta[i]-etap)**3,tp)
    for i in range(1,NX):
        H2=wr/a[i-1]**4+wm/a[i-1]**3+lam[i-1]
        if H2<=0: return None
        H=np.sqrt(H2); dx=X[i]-X[i-1]
        dt=dx/H; t[i]=t[i-1]+dt; eta[i]=eta[i-1]+dt/a[i-1]
        a3dt[i]=a[i]**3*dt
        Vn=V0rad(i)+4*np.pi/3*np.sum(a3dt[:i+1]*(eta[i]-eta[:i+1])**3)
        dV=max(Vn-V,0); W+=np.sqrt(dV)*xi[i]; V=Vn
        lam[i]=alpha*W/V/3 if V>0 else 0
    H2=wr+wm+lam[-1]
    if H2<=0 or np.any(wr/a**4+wm/a**3+lam<=0): return None
    return a,lam,np.sqrt(H2)
class EP(cosmo.Model):
    def __init__(self, alpha, wb, wc, xi):
        self.kind='ever'; self.ok=False
        r=history(alpha,wb,wc,xi)
        if r is None: return
        a,lam,h=r
        if not (0.5<h<0.9): return
        self.h,self.ob,self.oc=h,wb,wc
        self.Om=(wb+wc+0.000645)/h**2; self.Or=cosmo.omega_r(h); self.ODE=lam[-1]/h**2
        z=np.concatenate([np.linspace(0,3,600),np.geomspace(3.01,1200,600)])
        lz=interp1d(np.log(a),lam,bounds_error=False,fill_value=(lam[0],lam[-1]))(np.log(1/(1+z)))
        self.de=lz/h**2; self.zg=z
        self.E=np.sqrt(self.Or*(1+z)**4+self.Om*(1+z)**3+self.de)
        if np.any(~np.isfinite(self.E)): return
        chi=cumulative_trapezoid(1/self.E,z,initial=0)*cosmo.C/(100*h)
        self.chi=interp1d(z,chi,kind='cubic'); self.Ei=interp1d(z,self.E,kind='cubic')
        self.ok=True
        self.lam=lam; self.a=a
