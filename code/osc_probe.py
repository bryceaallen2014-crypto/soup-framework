# setup probe (before registering): does a 2D breathing lump (oscillon) form and persist in this medium?
import numpy as np
K=20.46; U=1.0; N=160; l=np.sqrt(K)
y,x=np.mgrid[0:N,0:N]; r2=(x-N/2)**2+(y-N/2)**2
edge=20; d=np.minimum.reduce([x,y,N-1-x,N-1-y]); gam=np.where(d<edge,0.5*(edge-d)/edge,0.0)
def force(th):
    lap=-4*th; lap+=np.roll(th,1,0)+np.roll(th,-1,0)+np.roll(th,1,1)+np.roll(th,-1,1)
    return K*lap-U*np.sin(th)
def energy(th,p):
    gx=np.roll(th,-1,1)-th; gy=np.roll(th,-1,0)-th
    return p**2/2+K/2*(gx**2+gy**2)+U*(1-np.cos(th))
for A,R in ((4.0,2*l),(5.0,2*l),(4.0,3*l)):
    th=A*np.exp(-r2/R**2); p=np.zeros_like(th); E0=energy(th,p)[r2<(50)**2].sum(); f=force(th); dt=0.05
    for s in range(int(400/dt)):
        p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5); th+=dt*p; f=force(th); p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5)
    e=energy(th,p); core=e[r2<15**2].sum()
    print(A,round(R,1),'kept in core',round(core/E0,3),'centre amp',round(float(np.abs(th).max()),2))
