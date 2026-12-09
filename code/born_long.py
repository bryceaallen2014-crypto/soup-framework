# NOT pre-registered: longer continuation (t = 12 pi) with 10,000 knots, to see where H and the |psi| alternative go.
import numpy as np, json, math
rng=np.random.default_rng(1)
modes=[(m,n) for m in range(1,5) for n in range(1,5)]
ms=np.array([m for m,n in modes],float); ns=np.array([n for m,n in modes],float)
E=(ms**2+ns**2)/2; ph=rng.uniform(0,2*np.pi,len(modes)); amp=np.ones(len(modes))/math.sqrt(len(modes))
def psi_grad(x,y,t):
    c=amp*np.exp(1j*(ph-E*t))*(2/np.pi)
    sx=np.sin(np.outer(x,ms)); cx=np.cos(np.outer(x,ms)); sy=np.sin(np.outer(y,ns)); cy=np.cos(np.outer(y,ns))
    psi=(sx*sy)@c; dx=((cx*ms)*sy)@c; dy=(sx*(cy*ns))@c
    return psi,dx,dy
def vel(x,y,t):
    psi,dx,dy=psi_grad(x,y,t); d=np.where(np.abs(psi)<1e-12,1e-12,psi)
    vx=np.imag(dx/d); vy=np.imag(dy/d)
    return np.clip(vx,-200,200),np.clip(vy,-200,200)
N=10000; x=rng.uniform(0,np.pi,N); y=rng.uniform(0,np.pi,N)
nb=16; fg=64
gx=(np.arange(nb*fg)+0.5)*np.pi/(nb*fg); GX,GY=np.meshgrid(gx,gx,indexing='ij')
def cell_psi2(t):
    p,_,_=psi_grad(GX.ravel(),GY.ravel(),t); a=np.abs(p.reshape(GX.shape))**2
    a=a.reshape(nb,fg,nb,fg).mean((1,3)); return a/a.sum()
def cell_abs(t):
    p,_,_=psi_grad(GX.ravel(),GY.ravel(),t); a=np.abs(p.reshape(GX.shape))
    a=a.reshape(nb,fg,nb,fg).mean((1,3)); return a/a.sum()
def H(x,y,t,ref):
    h,_,_=np.histogram2d(x,y,bins=nb,range=[[0,np.pi],[0,np.pi]]); r=h/h.sum(); q=ref(t)
    m=r>0; return float((r[m]*np.log(r[m]/q[m])).sum())
dt=0.002; T=12*np.pi; t=0.0; log=[]
H0=H(x,y,0,cell_psi2); A0=H(x,y,0,cell_abs); log.append((0.0,H0,A0))
step=0
while t<T-1e-9:
    k1=vel(x,y,t); k2=vel(x+dt/2*k1[0],y+dt/2*k1[1],t+dt/2); k3=vel(x+dt/2*k2[0],y+dt/2*k2[1],t+dt/2); k4=vel(x+dt*k3[0],y+dt*k3[1],t+dt)
    x=x+dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); y=y+dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
    x=np.abs(x); x=np.where(x>np.pi,2*np.pi-x,x); y=np.abs(y); y=np.where(y>np.pi,2*np.pi-y,y)   # reflect (psi=0 at walls)
    t+=dt; step+=1
    if step%int(round((np.pi/4)/dt))==0:
        log.append((t,H(x,y,t,cell_psi2),H(x,y,t,cell_abs))); print(log[-1],flush=True)
Hend=log[-1][1]; Aend=log[-1][2]
out=dict(log=log,H0=H0,Hend=Hend,ratio=Hend/H0,A0=A0,Aend=Aend,ratio_alt=Aend/A0,
 B1='PASS' if Hend<=0.1*H0 else 'FAIL',B2='PASS' if Aend>=0.5*A0 else 'FAIL')
print(json.dumps({k:v for k,v in out.items() if k!='log'},indent=1)); json.dump(out,open('born_long.json','w'),indent=1)
