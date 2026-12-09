"""Klein-Gordon wake: sea with wave speed c and clock (gap) frequency w0 = 2pi per tick. A tick at past time t_m leaves
field cos(w0*sqrt(s^2 - d^2/c^2))/sqrt(s^2 - d^2/c^2) (2D KG Green's function, inside light cone), read at the knot's own
ticks (s integer). Paraxial form (d << c s): phase = 2pi*s - pi*d^2/(c^2 s) -> h = cos(pi d^2/(c^2 s)) / s.
Local wavenumber = 2pi d/(c^2 s) = (w0/c^2) * (average speed over the lag): de Broglie with automatic smoothing.
Discrete-tick dynamics (as v131): v <- v(1-gam) - C*grad h - kap*x ; x <- x + v."""
import numpy as np
def run(Me,C,kap=0.0,c2=0.14,N=3000,gam=0.2,seed=0,v0=(0.14,0.0)):
    rng=np.random.default_rng(seed); L=int(6*Me)+2
    s=np.arange(1,L+1,dtype=float); w=np.exp(-s/Me)/s
    hist=np.zeros((L+1,2)); n_f=0; x=np.zeros(2); v=np.array(v0,float)+rng.normal(0,1e-3,2); X=np.zeros((N,2))
    for n in range(N):
        hist=np.roll(hist,1,0); hist[0]=x; n_f=min(n_f+1,L)   # deposit now (lag 0)
        m=n_f-1
        if m>0:
            d=x-hist[1:m+1]; d2=(d*d).sum(1); a=np.pi/(c2*s[:m])
            g=(-np.sin(a*d2)*2*a*w[:m])[:,None]*d          # grad of cos(a d^2)/s * exp
            F=-C*g.sum(0)
        else: F=0
        v=v*(1-gam)+F-kap*x; x=x+v; X[n]=x
    return X
if __name__=="__main__":
    for C in [0.001,0.002,0.004,0.008]:
        X=run(10,C,N=1500); sp=np.linalg.norm(np.diff(X[-300:],axis=0),axis=1).mean(); print('C',C,'free speed',round(sp,4))
