"""Frictionless inertial knot in bowl x'' = -w^2 x, plus wake impulses at its ticks (clock 2pi/tick).
Full 2D Klein-Gordon Green's function, causal: h(d,s) = cos(2pi*tau)/tau * exp(-s/Me) for d < c s, tau = sqrt(s^2 - d^2/c^2),
tau floored at TMIN=0.5 tick (clock cannot resolve less than half a period; regularizes the light-cone front). Zero outside."""
import numpy as np
C2=0.14; TMIN=0.5
def dhdd(d,s,Me):
    tau2=s*s-d*d/C2; inside=tau2>0; tau=np.sqrt(np.clip(tau2,TMIN**2,None))
    dh_dtau=-2*np.pi*np.sin(2*np.pi*tau)/tau-np.cos(2*np.pi*tau)/tau**2
    out=dh_dtau*(-d/(C2*tau))*np.exp(-s/Me)
    return np.where(inside,out,0.0)
def Ft_theory(R,w,Me=10,C=1.0):
    j=np.arange(1,6*Me+1.); th=w*1.0; d=2*R*np.abs(np.sin(j*th/2))+1e-12
    g=dhdd(d,j,Me)            # force = -C dh/dd * (x - x_j)/d ; tangential comp of (x-x_j) = R sin(j th)
    return -C*(g*R*np.sin(j*th)/d).sum()
def run(w,C,R0,N=6000,Me=10,sub=10):
    L=int(6*Me); hist=np.zeros((L,2)); n_f=0; x=np.array([R0,0.]); v=np.array([0.,w*R0]); dt=1/sub; X=np.zeros((N,2))
    s=np.arange(1,L+1.)
    for n in range(N):
        if n_f:
            dv=x-hist[:n_f]; d=np.hypot(dv[:,0],dv[:,1])+1e-12; g=dhdd(d,s[:n_f],Me)
            v=v-C*((g/d)[:,None]*dv).sum(0)            # wake impulse at tick
        hist=np.roll(hist,1,0); hist[0]=x; n_f=min(n_f+1,L)
        for _ in range(sub):                             # bowl: velocity Verlet, frictionless
            v=v-0.5*dt*w*w*x; x=x+dt*v; v=v-0.5*dt*w*w*x
        X[n]=x
    return X
def stable_radii(w,Rs=np.arange(0.2,3.0,0.002)):
    F=np.array([Ft_theory(R,w) for R in Rs]); out=[]
    for i in range(len(Rs)-1):
        if F[i]>0 and F[i+1]<=0: out.append(Rs[i]+(Rs[i+1]-Rs[i])*F[i]/(F[i]-F[i+1]))
    return np.array(out),F
if __name__=="__main__":
    for w in [0.08,0.12]:
        r,F=stable_radii(w); hb=C2/(2*np.pi)/w
        print('w',w,'stable R',r.round(3)); print('   R^2',(r**2).round(3),' dR^2',np.diff(r**2).round(3),' Bohr hbar/(m w)=%.3f'%hb, ' ratio',(np.diff(r**2)/hb).round(2))
        print('   max|Ft|',abs(F).max().round(3))
