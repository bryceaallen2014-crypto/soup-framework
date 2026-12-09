"""v141: self-consistent sea + knot. Units c=1, w0=1 (clock = sea gap frequency).
Sea:   phi_tt = lap(phi) - phi - g*q*rho(x-X)                     (2D Klein-Gordon, grid dx, leapfrog)
Clock: q_tt  = -(1/gam^2) * (q + g*phibar(X))                     (internal oscillator, proper time; gam from knot speed)
Knot:  M X_tt = -M wb^2 X - g*q*grad phibar(X)                    (bowl + sea force)
phibar = integral phi*rho, rho = normalized Gaussian width a. Same kernel for deposit and force (energy-consistent).
Absorbing sponge at the edges (outgoing radiation leaves the box)."""
import numpy as np
class Sea:
    def __init__(s,N=192,dx=0.5,dt=0.2,a=1.0,sponge=16):
        s.N,s.dx,s.dt,s.a=N,dx,dt,a; s.L=N*dx; x=(np.arange(N)-N/2+0.5)*dx; s.X,s.Y=np.meshgrid(x,x,indexing='ij')
        s.phi=np.zeros((N,N)); s.pi=np.zeros((N,N))
        r=np.minimum(np.arange(N),N-1-np.arange(N)); damp1=np.clip((sponge-r)/max(sponge,1),0,1)**2*0.5
        s.damp=np.maximum(damp1[:,None],damp1[None,:])
    def lap(s,f): return (np.roll(f,1,0)+np.roll(f,-1,0)+np.roll(f,1,1)+np.roll(f,-1,1)-4*f)/s.dx**2
    def rho(s,P):
        return np.exp(-((s.X-P[0])**2+(s.Y-P[1])**2)/(2*s.a**2))/(2*np.pi*s.a**2)
def energy(sea,q,qd,P,V,M,wb,g,gam=1.0):
    gx,gy=np.gradient(sea.phi,sea.dx); E_f=0.5*((sea.pi**2+gx**2+gy**2+sea.phi**2).sum())*sea.dx**2
    rho=sea.rho(P); pb=(sea.phi*rho).sum()*sea.dx**2
    return E_f+0.5*(gam**2*qd**2+q*q)+g*q*pb+0.5*M*(V@V)+0.5*M*wb**2*(P@P)
def run(wb,R0,g=0.3,M=1.0,T=2000,q0=1.0,N=192,record=10,sea=None):
    sea=sea or Sea(N=N); dt=sea.dt; dA=sea.dx**2
    P=np.array([R0,0.]); V=np.array([0.,wb*R0]); q=q0; qd=0.0; out=[]
    for n in range(int(T/dt)):
        rho=sea.rho(P); pb=(sea.phi*rho).sum()*dA
        gx,gy=np.gradient(sea.phi,sea.dx); gpb=np.array([(gx*rho).sum()*dA,(gy*rho).sum()*dA])
        gam2=1/max(1-V@V,1e-3)
        # kick-drift (symplectic Euler variant)
        qd+=dt*(-(q+g*pb)/gam2); V+=dt*(-wb*wb*P-g*q*gpb/M)
        sea.pi+=dt*(sea.lap(sea.phi)-sea.phi-g*q*rho) - sea.damp*sea.pi*dt
        sea.phi+=dt*sea.pi; q+=dt*qd; P=P+dt*V
        if n%int(record/dt)==0: out.append((n*dt,P[0],P[1],q,qd,np.hypot(*P)))
    return np.array(out),sea
